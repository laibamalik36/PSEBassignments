
from django import forms
from .models import Department, Employee


class DepartmentForm(forms.ModelForm):

    class Meta:
        model = Department
        fields = ['title', 'is_active']

class EmployeeForm(forms.ModelForm):

    class Meta:
        model = Employee
        fields = ['name', 'age', 'department']