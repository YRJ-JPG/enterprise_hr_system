from django.db import models
from django.contrib.auth.models import User


class Department(models.Model):
    """Отдел (Department) 模型"""
    name = models.CharField(max_length=100, verbose_name="Название отдела")
    description = models.TextField(blank=True, verbose_name="Описание отдела")
    manager = models.ForeignKey('Employee', on_delete=models.SET_NULL,
                                null=True, blank=True, related_name='managed_departments',
                                verbose_name="Менеджер отдела")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Отдел"
        verbose_name_plural = "Отделы"


class Employee(models.Model):
    """Сотрудник (Employee) 模型"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    department = models.ForeignKey(Department, on_delete=models.SET_NULL,
                                   null=True, blank=True, verbose_name="Отдел")
    position = models.CharField(max_length=100, verbose_name="Должность")
    hire_date = models.DateField(verbose_name="Дата приема на работу")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    address = models.TextField(verbose_name="Адрес")
    salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Зарплата")
    is_active = models.BooleanField(default=True, verbose_name="Активный сотрудник")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"

    class Meta:
        verbose_name = "Сотрудник"
        verbose_name_plural = "Сотрудники"


class Vacation(models.Model):
    """Отпуск (Vacation) 模型"""
    STATUS_CHOICES = [
        ('pending', 'Ожидание'),
        ('approved', 'Утвержден'),
        ('rejected', 'Отклонен'),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name="Сотрудник")
    start_date = models.DateField(verbose_name="Дата начала")
    end_date = models.DateField(verbose_name="Дата окончания")
    reason = models.TextField(verbose_name="Причина отпуска")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES,
                              default='pending', verbose_name="Статус")
    approved_by = models.ForeignKey(Employee, on_delete=models.SET_NULL,
                                    null=True, blank=True, related_name='approved_vacations',
                                    verbose_name="Утверждено")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Отпуск {self.employee} ({self.start_date} - {self.end_date})"

    class Meta:
        verbose_name = "Отпуск"
        verbose_name_plural = "Отпуски"