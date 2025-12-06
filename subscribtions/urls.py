from django.urls import path
from . import views

urlpatterns = [
    path("checkout/",views.checkout),
    path("webhook/",views.webhook),
    path("success/",views.success)
]