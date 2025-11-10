# auth_app/views.py
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Payslip


# Replace these with your actual five allowed admin usernames
ALLOWED_ADMINS = ['prasanna', 'admin2', 'admin3', 'admin4', 'admin5']

def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff and username in ALLOWED_ADMINS:
            login(request, user)
            return redirect('payslip')
        else:
            messages.error(request, 'Invalid login credentials or not authorized.')
    return render(request, 'auth_app/login.html')

def payslip_page(request):
    if request.method == 'POST':
        data = request.POST
        gross_earnings = int(data['basic']) + int(data['incentive'])
        total_deduction = int(data['income_tax'])
        net_payable = gross_earnings - total_deduction

        payslip = Payslip.objects.create(
            employee_name = data['employee_name'],
            employee_id = data['employee_id'],
            pay_period = data['pay_period'],
            payment_date = data['payment_date'],
            paid_days = int(data['paid_days']),
            loss_pay_days = int(data['loss_pay_days']),
            basic = int(data['basic']),
            incentive = int(data['incentive']),
            income_tax = int(data['income_tax']),
            gross_earnings = gross_earnings,
            total_deduction = total_deduction,
            net_payable = net_payable
        )
        # Redirect step: send user to salaryslip page with the current payslip id
        return redirect('salaryslip', pk=payslip.pk)

    return render(request, 'auth_app/payslip.html')

def salaryslip_page(request, pk):
    payslip = get_object_or_404(Payslip, pk=pk)
    return render(request, 'auth_app/salaryslip.html', {'payslip': payslip})