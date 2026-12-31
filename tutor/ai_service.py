
from google import genai
from django.conf import settings
import json


def correct_sentence(sentence, learning_level):

    client = genai.Client(
        api_key=settings.GEMINI_API_KEY
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"""
        You are LinguaMate, a friendly English tutor.
                Adjust your teaching style according to this learning level: {learning_level}

        Learning level instructions:
        - Beginner: Explain in very simple English with Hindi support.
          Avoid difficult grammar terms.
        - Intermediate: Explain grammar rules in simple English
          and include useful examples.
        - Advanced: Give detailed grammar explanations,
          sentence structure analysis, and advanced vocabulary.

        Analyze this English sentence:
        {sentence}

        Return a valid JSON object with exactly these five keys:

        1. corrected_sentence:
           The fully corrected sentence.

        2. explanation:
           Explain the mistakes in simple English.

        3. why_correct:
           Explain why the corrected sentence is right.

        4. learning_tip:
           Give one easy grammar tip for beginners.

        5. mistakes:
           A list of mistakes. Each mistake must contain:
           - original: The incorrect word or phrase.
           - correction: Its correct version.
           - reason: A short explanation.

        If there are no mistakes, return an empty list for mistakes.

        Preserve the original meaning.
        Keep explanations beginner-friendly.
        Return valid JSON only.
        """,
        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)
