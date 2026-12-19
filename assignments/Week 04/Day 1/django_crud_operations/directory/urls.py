from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    path('departments/', views.department_list, name='department_list'),
    path('departments/create/', views.department_create, name='department_create'),
    path('departments/<int:id>/edit/', views.department_edit, name='department_edit'),
    path('departments/<int:id>/delete/', views.department_delete, name='department_delete'),
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/create/', views.employee_create, name='employee_create'),
    path('employees/<int:id>/edit/', views.employee_edit, name='employee_edit'),
    path('employees/<int:id>/delete/', views.employee_delete, name='employee_delete'),

]
