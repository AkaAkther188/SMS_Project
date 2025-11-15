from django.contrib import admin



# Register your models here.
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, OTP, UserProfile
# Register CustomUser
admin.site.register(CustomUser)
admin.site.register(UserProfile)
# Register other models
@admin.register(OTP)
class OTPAdmin(admin.ModelAdmin):
    list_display = ('email', 'otp', 'created_at', 'attempts')
    list_filter = ('created_at',)
    search_fields = ('email', 'otp')
