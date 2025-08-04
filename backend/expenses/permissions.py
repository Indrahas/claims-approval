
from django.http import JsonResponse

def role_required(roles):
    def decorator(fn):
        def wrapper(request, *args, **kwargs):
            user = getattr(request, "auth_user", None)
            if not user or user.get("role") not in roles:
                return JsonResponse({"error":"forbidden"}, status=403)
            return fn(request,*args,**kwargs)
        return wrapper
    return decorator
