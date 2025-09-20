from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Patient, HeartRateRecord

# Register your models here.

class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ("email",)
    list_filter = ("email",)
    fieldsets = (
        (None, {"fields": ("email", "password")}),

    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "email", "password", "is_active"
            )}
        ),
    )
    search_fields = ("email",)
    ordering = ("email",)

admin.site.register(User,CustomUserAdmin)

class PatientAdmin(admin.ModelAdmin):
    fields = [
        'user',
        'first_name',
        'last_name',
        'date_of_birth',
        'gender',
        'contact_number'
    ]
    list_display = [
        'user',
        'first_name',
        'last_name',
        'date_of_birth',
        'gender',
        'contact_number',
        'created_at'
    ]

admin.site.register(Patient,PatientAdmin)

class HeartrateAdmin(admin.ModelAdmin):
    fields = [
        'patient',
        'heart_rate'
    ]
    list_display = [
        'patient',
        'heart_rate',
        'timestamp',
    ]

admin.site.register(HeartRateRecord,HeartrateAdmin)
