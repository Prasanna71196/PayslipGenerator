# auth_app/models.py
from django.db import models

class Payslip(models.Model):
    employee_name = models.CharField(max_length=100)
    employee_id = models.CharField(max_length=20)
    pay_period = models.CharField(max_length=50)
    payment_date = models.CharField(max_length=30)
    paid_days = models.PositiveIntegerField()
    loss_pay_days = models.PositiveIntegerField()
    basic = models.PositiveIntegerField()
    incentive = models.PositiveIntegerField()
    income_tax = models.PositiveIntegerField()
    gross_earnings = models.PositiveIntegerField()
    total_deduction = models.PositiveIntegerField()
    net_payable = models.PositiveIntegerField()
    generated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payslip: {self.employee_name} ({self.pay_period})"
