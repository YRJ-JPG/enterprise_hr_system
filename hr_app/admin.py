from django.contrib import admin
from .models import Employee, Department, Vacation

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'manager', 'created_at']
    search_fields = ['name']
    list_filter = ['created_at']

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['user', 'department', 'position', 'hire_date', 'is_active']
    search_fields = ['user__first_name', 'user__last_name', 'position']
    list_filter = ['department', 'is_active', 'hire_date']

@admin.register(Vacation)
class VacationAdmin(admin.ModelAdmin):
    list_display = ['employee', 'start_date', 'end_date', 'status', 'created_at']
    list_filter = ['status', 'start_date', 'end_date']
    search_fields = ['employee__user__first_name', 'employee__user__last_name']