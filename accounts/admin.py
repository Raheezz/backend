# accounts/admin.py
from django.contrib import admin
from django.contrib.auth import get_user_model

User = get_user_model()

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("username", "email", "is_active", "is_verified", "is_staff")
    list_filter = ("is_active", "is_verified", "is_staff")
    search_fields = ("username", "email")
    ordering = ("username",)
    list_editable = ("is_active", "is_verified")  # ✅ approve directly from list
