from django.contrib import admin
from .models import Employee, Task

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('name', 'email')

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'employee', 'status', 'approved')
    list_filter = ('status', 'approved')
