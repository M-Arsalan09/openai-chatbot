import logging
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.conf import settings
from openai import OpenAI
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

# Configure logging
logger = logging.getLogger(__name__)

# Initialize OpenAI client
client = OpenAI(api_key=settings.OPENAI_API_KEY)

@api_view(['GET'])
@csrf_exempt
def health_check(request):
    return Response({"status": "ok"}, status=status.HTTP_200_OK)

@api_view(['POST'])
@csrf_exempt
def chat_with_openai(request):
    """
    Handle chat requests to OpenAI API.
    
    Expected JSON payload:
    {
        "message": "User's message to send to OpenAI"
    }
    
    Returns:
    {
        "response": "OpenAI's response",
        "success": true/false,
        "error": "Error message if any"
    }
    """
    try:
        # Parse request data
        if not request.data:
            logger.warning("Empty request received")
            return Response(
                {"error": "Request body is empty", "success": False},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user_message = request.data.get('message')
        
        if not user_message:
            logger.warning("Message field missing in request")
            return Response(
                {"error": "Message field is required", "success": False},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not isinstance(user_message, str):
            logger.warning("Message field must be a string")
            return Response(
                {"error": "Message must be a string", "success": False},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Validate message length
        if len(user_message.strip()) == 0:
            logger.warning("Empty message received")
            return Response(
                {"error": "Message cannot be empty", "success": False},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if len(user_message) > 4000:  # Reasonable limit
            logger.warning("Message too long")
            return Response(
                {"error": "Message is too long (max 4000 characters)", "success": False},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        logger.info(f"Processing chat request with message length: {len(user_message)}")
        
        
        # Make request to OpenAI
        try:
            prompt = f"""
            You are a helpful and friendly assistant. Your task is to answer user's message in a brief and concise manner.
            User's message: {user_message}
            """
            response = client.responses.create(
                model=getattr(settings, 'OPENAI_MODEL', 'gpt-3.5-turbo'),
                input=prompt
            )
            
            ai_response = response.output_text
            logger.info("Successfully received response from OpenAI")
            
            return Response({
                "response": ai_response,
                "success": True,
            }, status=status.HTTP_200_OK)
            
        except Exception as e:
            logger.error(f"OpenAI error: {str(e)}")
            return Response(
                {"error": "Error in OpenAI", "success": False},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    except Exception as e:
        logger.error(f"Unexpected server error: {str(e)}")
        return Response(
            {"error": "Internal server error", "success": False},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
