
from django.urls import path
from .auth import login
from . import views

urlpatterns = [
    path("auth/login/", login),
    path("auth/me/", views.me),
    path("reports/", views.my_reports),
    path("reports/create/", views.create_report),
    path("reports/<str:rid>/submit/", views.submit_report),
    path("manager/queue/", views.approval_queue),
    path("manager/<str:rid>/approve/", views.approve),
    path("manager/<str:rid>/reject/", views.reject),
    path("finance/<str:rid>/reimburse/", views.reimburse),
]
