from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('user', 'department', 'designation', 'is_active')
    list_filter = ('is_active', 'department')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'designation')
