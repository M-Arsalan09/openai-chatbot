from django.urls import path
from . import views

urlpatterns = [
    path('chat/', views.chat_with_openai, name='chat_with_openai'),
    path('health/', views.health_check, name='health_check'),
]
