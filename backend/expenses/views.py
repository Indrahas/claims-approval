
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view
from rest_framework.pagination import PageNumberPagination
from mongoengine.queryset.visitor import Q
from decimal import Decimal

from .models import ExpenseReport, ExpenseItem, User
from .serializers import ExpenseReportSerializer
from .auth import require_auth
from .permissions import role_required

def with_auth(fn):
    def wrapper(request, *args, **kwargs):
        data = require_auth(request)
        if not data:
            return JsonResponse({"error":"unauthorized"}, status=401)
        request.auth_user = data
        return fn(request, *args, **kwargs)
    return wrapper

def compute_total(items):
    return sum(Decimal(str(it["amount"])) for it in items)

def policy_check(items):
    flags = []
    for it in items:
        amt = Decimal(str(it["amount"]))
        if it.get("category") == "MEALS" and amt > Decimal("1500"):
            flags.append("OVER_LIMIT_MEALS")
        if not it.get("receipt_url"):
            flags.append("MISSING_RECEIPT")
    return list(sorted(set(flags)))

@api_view(["GET"])
@with_auth
def me(request):
    return JsonResponse({"email": request.auth_user["sub"], "role": request.auth_user.get("role")})

@api_view(["POST"])
@with_auth
@csrf_exempt
def create_report(request):
    payload = request.data
    payload["owner_email"] = request.auth_user["sub"]
    payload["total"] = str(compute_total(payload.get("items", [])))
    payload["policy_flags"] = policy_check(payload.get("items", []))
    er = ExpenseReport(**payload).save()
    return JsonResponse(ExpenseReportSerializer(er).data, status=201)

@api_view(["GET"])
@with_auth
def my_reports(request):
    email = request.auth_user["sub"]
    qs = ExpenseReport.objects(owner_email=email).order_by("-created_at")
    data = [ExpenseReportSerializer(x).data for x in qs[:50]]
    return JsonResponse({"results": data})

@api_view(["GET"])
@with_auth
@role_required(["MANAGER","FINANCE"])
def approval_queue(request):
    qs = ExpenseReport.objects(state__in=["SUBMITTED","APPROVED"]).order_by("created_at")
    data = [ExpenseReportSerializer(x).data for x in qs[:50]]
    return JsonResponse({"results": data})

@api_view(["POST"])
@with_auth
def submit_report(request, rid):
    er = ExpenseReport.objects(id=rid, owner_email=request.auth_user["sub"]).first()
    if not er:
        return JsonResponse({"error":"not_found"}, status=404)
    if er.state != "DRAFT":
        return JsonResponse({"error":"invalid_state"}, status=400)
    er.state = "SUBMITTED"
    er.save()
    return JsonResponse(ExpenseReportSerializer(er).data)

@api_view(["POST"])
@with_auth
@role_required(["MANAGER"])
def approve(request, rid):
    er = ExpenseReport.objects(id=rid).first()
    if not er:
        return JsonResponse({"error":"not_found"}, status=404)
    if er.state != "SUBMITTED":
        return JsonResponse({"error":"invalid_state"}, status=400)
    er.state = "APPROVED"
    er.save()
    return JsonResponse(ExpenseReportSerializer(er).data)

@api_view(["POST"])
@with_auth
@role_required(["MANAGER"])
def reject(request, rid):
    er = ExpenseReport.objects(id=rid).first()
    if not er:
        return JsonResponse({"error":"not_found"}, status=404)
    if er.state != "SUBMITTED":
        return JsonResponse({"error":"invalid_state"}, status=400)
    er.state = "REJECTED"
    er.save()
    return JsonResponse(ExpenseReportSerializer(er).data)

@api_view(["POST"])
@with_auth
@role_required(["FINANCE"])
def reimburse(request, rid):
    er = ExpenseReport.objects(id=rid).first()
    if not er:
        return JsonResponse({"error":"not_found"}, status=404)
    if er.state != "APPROVED":
        return JsonResponse({"error":"invalid_state"}, status=400)
    er.state = "REIMBURSED"
    er.save()
    return JsonResponse(ExpenseReportSerializer(er).data)
