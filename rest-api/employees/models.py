from django.db import models
from django.conf import settings

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Employee(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    date_joined = models.DateField()
    department_ref = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="employees"
    )
    salary = models.DecimalField(
     max_digits=10,
     decimal_places=2,
     db_index=True
    )
    
    user = models.OneToOneField(
    settings.AUTH_USER_MODEL,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name="employee_record"
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class EmployeeProfile(models.Model):
    
    employee = models.OneToOneField(
        Employee,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    phone = models.CharField(max_length=20)
    address = models.TextField()
    emergency_contact = models.CharField(max_length=100)

    def __str__(self):
        return f"Profile of {self.employee.first_name}"
    
class Project(models.Model):
    
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    employees = models.ManyToManyField(
        Employee,
        related_name="projects",
        blank=True
    )

    def __str__(self):
        return self.name
    
