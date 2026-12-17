
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.hashers import make_password
from .models import  Department, Employee
from .forms import DepartmentForm, EmployeeForm


def home(request):
    departments = Department.objects.all()
    employees = Employee.objects.select_related("department").all()

    return render(request, "directory/home.html", {
        "departments": departments,
        "employees": employees,
    })



def department_list(request):

    departments = Department.objects.all()

    return render(
        request,
        'directory/department/departments.html',
        {'departments': departments}
    )


# Create department
def department_create(request):

    if request.method == 'POST':
        form = DepartmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('department_list')

    else:
        form = DepartmentForm()

    return render(
        request,
        'directory/department/form.html',
        {'form': form}
    )


# Edit department
def department_edit(request, id):

    department = get_object_or_404(Department, id=id)

    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            form.save()
            return redirect('department_list')

    else:
        form = DepartmentForm(instance=department)

    return render(
        request,
        'directory/department/form.html',
        {'form': form}
    )


# Delete department
def department_delete(request, id):

    department = get_object_or_404(Department, id=id)

    if request.method == 'POST':
        department.delete()
        return redirect('department_list')

    return render(
        request,
        'directory/department/department_delete.html',
        {'department': department}
    )
