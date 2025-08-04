
import os, time, jwt
from passlib.hash import bcrypt
from django.http import JsonResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from .models import User
from .serializers import UserSerializer

SECRET = os.getenv("DJANGO_SECRET","devsecret")
TTL_MIN = int(os.getenv("JWT_EXPIRES_MIN","120"))

def hash_pw(pw: str) -> str:
    return bcrypt.hash(pw)

def verify_pw(pw: str, h: str) -> bool:
    return bcrypt.verify(pw, h)

def make_token(payload: dict) -> str:
    exp = int(time.time()) + TTL_MIN*60
    payload = {**payload, "exp": exp}
    return jwt.encode(payload, SECRET, algorithm="HS256")

@api_view(["POST"])
@permission_classes([AllowAny])
def login(request):
    data = request.data
    email = data.get("email")
    pw = data.get("password")
    u = User.objects(email=email).first()
    if not u or not verify_pw(pw, u.password_hash):
        return JsonResponse({"error":"invalid_credentials"}, status=401)
    token = make_token({"sub": u.email, "role": u.role})
    return JsonResponse({"token": token, "user": UserSerializer(u).data})

def require_auth(request):
    hdr = request.headers.get("Authorization","")
    if not hdr.startswith("Bearer "):
        return None
    token = hdr[7:]
    try:
        data = jwt.decode(token, SECRET, algorithms=["HS256"])
        return data
    except Exception:
        return None
