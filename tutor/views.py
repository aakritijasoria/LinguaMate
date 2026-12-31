
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.utils.text import Truncator

import json

from .ai_service import correct_sentence
from .chat_service import chat_with_tutor
from .models import ChatConversation, ChatMessage


def home(request):
    original_sentence = ""
    corrected_sentence = ""
    explanation = ""
    why_correct = ""
    learning_tip = ""
    mistakes = []
    mistakes_count = 0
    error_message = ""
    learning_level = "beginner"

    if request.method == "POST":
        original_sentence = request.POST.get("sentence", "").strip()
        learning_level = request.POST.get("learning_level", "beginner")

        if original_sentence:
            try:
                result = correct_sentence(original_sentence, learning_level)

                corrected_sentence = result.get("corrected_sentence", "")
                explanation = result.get("explanation", "")
                why_correct = result.get("why_correct", "")
                learning_tip = result.get("learning_tip", "")
                mistakes = result.get("mistakes", [])
                mistakes_count = len(mistakes)

            except Exception as e:
                error_message = str(e)

    return render(request, "tutor/home.html", {
        "original_sentence": original_sentence,
        "corrected_sentence": corrected_sentence,
        "explanation": explanation,
        "why_correct": why_correct,
        "learning_tip": learning_tip,
        "mistakes": mistakes,
        "error_message": error_message,
        "mistakes_count": mistakes_count,
        "learning_level": learning_level,
    })


def chatbot(request):
    if not request.session.session_key:
        request.session.create()

    session_key = request.session.session_key

    conversations = ChatConversation.objects.filter(
        session_key=session_key
    )

    conversation_id = request.GET.get("chat")

    conversation = None
    messages = []

    if conversation_id:
        conversation = get_object_or_404(
            ChatConversation,
            id=conversation_id,
            session_key=session_key
        )

        messages = conversation.messages.all()

    return render(request, "tutor/chatbot.html", {
        "conversations": conversations,
        "conversation": conversation,
        "messages": messages,
    })


@require_POST
def new_chat(request):
    if not request.session.session_key:
        request.session.create()

    conversation = ChatConversation.objects.create(
        session_key=request.session.session_key,
        title="New Chat"
    )

    return JsonResponse({
        "conversation_id": conversation.id
    })


@require_POST
def chatbot_api(request):
    try:
        data = json.loads(request.body)

        message = data.get("message", "").strip()
        conversation_id = data.get("conversation_id")

        if not message:
            return JsonResponse({
                "error": "Please enter a message."
            }, status=400)

        if not request.session.session_key:
            request.session.create()

        conversation = get_object_or_404(
            ChatConversation,
            id=conversation_id,
            session_key=request.session.session_key
        ) if conversation_id else ChatConversation.objects.create(
            session_key=request.session.session_key,
            title=Truncator(message).chars(45)
        )

        chat_history = [
            {"role": msg.role, "content": msg.content}
            for msg in conversation.messages.all()
        ]

        reply = chat_with_tutor(message, chat_history)

        ChatMessage.objects.create(
            conversation=conversation,
            role="user",
            content=message
        )

        ChatMessage.objects.create(
            conversation=conversation,
            role="assistant",
            content=reply
        )

        if conversation.title == "New Chat":
            conversation.title = Truncator(message).chars(45)

        conversation.save()

        return JsonResponse({
            "reply": reply,
            "conversation_id": conversation.id
        })

    except Exception as e:
        return JsonResponse({
            "error": str(e)
        }, status=500)


@require_POST
def clear_chat(request):
    conversation_id = request.POST.get("conversation_id")

    if conversation_id:
        conversation = get_object_or_404(
            ChatConversation,
            id=conversation_id,
            session_key=request.session.session_key
        )
        conversation.delete()

    return JsonResponse({
        "message": "Conversation deleted successfully!"
    })


@require_POST
def delete_chat(request, conversation_id):
    if not request.session.session_key:
        return JsonResponse({"error": "Session not found."}, status=400)

    conversation = get_object_or_404(
        ChatConversation,
        id=conversation_id,
        session_key=request.session.session_key
    )

    conversation.delete()

    return JsonResponse({
        "message": "Conversation deleted successfully!"
    })
