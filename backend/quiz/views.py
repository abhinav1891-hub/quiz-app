from rest_framework.decorators import api_view
from rest_framework.response import Response

from .gemini_service import generate_quiz


@api_view(["GET"])
def health(request):
    return Response({"status": "ok", "message": "QuizTube backend is running"})


@api_view(["POST"])
def generate_quiz_view(request):
    topic = str(request.data.get("topic", "")).strip()
    try:
        count = int(request.data.get("count", 5))
    except ValueError:
        return Response({"error": "count must be a number"}, status=400)

    if not topic:
        return Response({"error": "topic is required"}, status=400)
    if not 1 <= count <= 10:
        return Response({"error": "count must be between 1 and 10"}, status=400)

    try:
        quiz = generate_quiz(topic, count)
    except RuntimeError as e:
        return Response({"error": str(e)}, status=502)

    return Response(quiz)