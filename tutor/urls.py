
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('chatbot/', views.chatbot, name='chatbot'),

    path('chatbot/new/', views.new_chat, name='new_chat'),

    path('chatbot/api/', views.chatbot_api, name='chatbot_api'),

    path('chatbot/clear/', views.clear_chat, name='clear_chat'),

    path(
        'chatbot/delete/<int:conversation_id>/',
        views.delete_chat,
        name='delete_chat'
    ),
]
