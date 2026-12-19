
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.hashers import make_password
from .models import  Department, Employee
from .forms import DepartmentForm, EmployeeForm


def home(request):
    departments = Department.objects.all()
    employees = Employee.objects.select_related("department").all()
    department_count = departments.count()
    employee_count = employees.count()

    return render(request, "directory/home.html", {
        "departments": departments,
        "employees": employees,
        "department_count": department_count,
        "employee_count": employee_count,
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



    # Display all Employees
def employee_list(request):

    employees = Employee.objects.all()

    return render(
        request,
        'directory/employees/employees.html',
        {'employees': employees}
    )


# Create employee
def employee_create(request):

    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('employee_list')

    else:
        form = EmployeeForm()

    return render(request, 'directory/employees/form.html', {'form': form})


# Edit employee
def employee_edit(request, id):

    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            return redirect('employee_list')

    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'directory/employees/form.html', {'form': form})


# Delete employee
def employee_delete(request, id):

    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')

    return render(
        request,
        'directory/employees/employee_delete.html',
        {'employee': employee}
    )

