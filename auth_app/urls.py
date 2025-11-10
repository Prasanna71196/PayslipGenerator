# auth_app/urls.py
from django.urls import path
from django.shortcuts import render
from .views import admin_login, payslip_page,salaryslip_page

urlpatterns = [
    path('', admin_login, name='login'),
    path('payslip/', payslip_page, name='payslip'),
     path('salaryslip/<int:pk>/', salaryslip_page, name='salaryslip'),
]
