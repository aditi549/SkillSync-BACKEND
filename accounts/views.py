from django.http import JsonResponse
from django.contrib.auth.hashers import make_password, check_password
from django.views.decorators.csrf import csrf_exempt
import json
from .models import User


@csrf_exempt   # ✅ ADD THIS LINE
def register(request):
    if request.method == "POST":
        data = json.loads(request.body)

        username = data.get("username")
        email = data.get("email")
        password = data.get("password")

        hashed_password = make_password(password)

        User.objects.create(
    username=username,
    email=email,
    password=hashed_password,
    skills = data.get("skills", ""),
    career_goal = data.get("career_goal", "Not Provided")
)

        return JsonResponse({"message": "User registered successfully"})

    return JsonResponse({"error": "Invalid request"})
@csrf_exempt
def login(request):
    if request.method == "POST":
        data = json.loads(request.body)

        email = data.get("email")
        password = data.get("password")

        try:
            user = User.objects.get(email=email)

            if check_password(password, user.password):
                return JsonResponse({"message": "Login successful"})
            else:
                return JsonResponse({"error": "Invalid password"})

        except User.DoesNotExist:
            return JsonResponse({"error": "User not found"})

    return JsonResponse({"error": "Invalid request"})