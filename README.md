## chatbot — Chat API

Minimal Django REST API exposing OpenAI-backed chat and a health check.

### Endpoints

- GET `/api/health/`
  - 200 response:
    ```json
    { "status": "ok" }
    ```

- POST `/api/chat/`
  - Request headers: `Content-Type: application/json`
  - Request body:
    ```json
    { "message": "Your message to send to OpenAI" }
    ```
  - 200 response:
    ```json
    { "response": "OpenAI response text", "success": true }
    ```
  - Error response (e.g., 400/500):
    ```json
    { "error": "Error description", "success": false }
    ```

### Quick Start

- Requirements: Python 3.11+ or Docker, OpenAI API key
- Environment (.env in project root):
  ```bash
  SECRET_KEY=your-django-secret-key
  OPENAI_API_KEY=your-openai-api-key
  # Optional
  OPENAI_MODEL=gpt-3.5-turbo
  OPENAI_MAX_TOKENS=1000
  OPENAI_TEMPERATURE=0.7
  ```

#### Run locally
```bash
python -m venv env
./env/Scripts/activate  # Windows: env\Scripts\activate; macOS/Linux: source env/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

#### Run with Docker
```bash
docker-compose up --build
```

### curl examples

- Health check
  ```bash
  curl -s http://localhost:8000/api/health/
  ```

- Chat
  ```bash
  curl -X POST http://localhost:8000/api/chat/ \
    -H "Content-Type: application/json" \
    -d '{"message": "Hello"}'
  ```