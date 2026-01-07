# authentication/urls.py
from django.urls import path, include
from .views import (
     CheckAuthView,
    LogoutView, AdminCreateUserView,
    telegram_callback, verify_code
)

urlpatterns = [
    # Kirish uchun
    path('telegram/callback/', telegram_callback, name='telegram_callback'),
    path('verify-code/', verify_code, name='verify_code'),
    path('check-auth/', CheckAuthView.as_view(), name='check-auth'),
    path('logout/', LogoutView.as_view(), name='logout'),

    # Admin uchun
    path('admin/create-user/', AdminCreateUserView.as_view(), name='admin-create-user'),
]


