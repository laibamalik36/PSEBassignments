from django.shortcuts import render
from .models import Department, Employee

def home(request):
    departments = Department.objects.all()
    employees = Employee.objects.select_related("department").all()

    return render(request, "directory/home.html", {
        "departments": departments,
        "employees": employees,
    })

    
