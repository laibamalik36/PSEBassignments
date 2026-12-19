

from django import forms
from .models import Department, Employee


class DepartmentForm(forms.ModelForm):

    class Meta:
        model = Department
        fields = ['title', 'is_active']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter department title',
                'id': 'test'
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }

    def clean_title(self):
        title = self.cleaned_data.get('title')
        title = title.strip() if title else ''

        if not title:
            raise forms.ValidationError('Department title is required.')

        return title


class EmployeeForm(forms.ModelForm):

    class Meta:
        model = Employee
        fields = ['name', 'age', 'department']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter employee name'
            }),

            'age': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter age'
            }),

            'department': forms.Select(attrs={
                'class': 'form-select'
            })
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        name = name.strip() if name else ''

        if not name:
            raise forms.ValidationError('Employee name is required.')

        return name

    def clean_age(self):
        age = self.cleaned_data.get('age')

        if age is None:
            raise forms.ValidationError('Age is required.')

        if age < 18:
            raise forms.ValidationError('Age must be at least 18.')

        return age
