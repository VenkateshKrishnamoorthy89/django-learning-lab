from django.contrib import admin

from .models import Employee, Department, EmployeeProfile, Project


admin.site.register(Employee)
admin.site.register(Department)
admin.site.register(EmployeeProfile)
admin.site.register(Project)