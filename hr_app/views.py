from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from .models import Employee, Department, Vacation


def app_page_list(request):
    """应用程序页面列表"""
    app_pages = [
        {
            'name': 'Сотрудники (Employees)',
            'url': '/hr/employees/',
            'description': 'Управление информацией о сотрудниках: добавление, редактирование, просмотр деталей'
        },
        {
            'name': 'Отделы (Departments)',
            'url': '/hr/departments/',
            'description': 'Управление организационной структурой компании и отделами'
        },
        {
            'name': 'Отпуски (Vacations)',
            'url': '/hr/vacations/',
            'description': 'Управление заявками на отпуск, утверждение и отслеживание статуса'
        }
    ]

    return render(request, 'hr_app/app_page_list.html', {'app_pages': app_pages})


# ==================== Сотрудник (Employee) 视图 ====================

def employee_list(request):
    """Список сотрудников"""
    context = {
        'page_title': 'Список сотрудников',
        'page_description': 'Просмотр и управление информацией о всех сотрудниках компании'
    }
    return render(request, 'hr_app/employee_list.html', context)


def employee_add(request):
    """Добавление нового сотрудника"""
    context = {
        'page_title': 'Добавить сотрудника',
        'page_description': 'Создание новой записи сотрудника в системе'
    }
    return render(request, 'hr_app/employee_form.html', context)


def employee_detail(request, employee_id):
    """Детальная информация о сотруднике"""
    context = {
        'page_title': 'Информация о сотруднике',
        'page_description': 'Подробная информация о выбранном сотруднике',
        'employee_id': employee_id
    }
    return render(request, 'hr_app/employee_detail.html', context)


def employee_edit(request, employee_id):
    """Редактирование информации о сотруднике"""
    context = {
        'page_title': 'Редактировать сотрудника',
        'page_description': 'Изменение информации о сотруднике',
        'employee_id': employee_id
    }
    return render(request, 'hr_app/employee_form.html', context)


def employee_delete(request, employee_id):
    """Удаление сотрудника"""
    return JsonResponse({'status': 'success', 'message': 'Сотрудник удален'})


# ==================== Отдел (Department) 视图 ====================

def department_list(request):
    """Список отделов"""
    context = {
        'page_title': 'Список отделов',
        'page_description': 'Просмотр и управление организационной структурой компании'
    }
    return render(request, 'hr_app/department_list.html', context)


def department_add(request):
    """Добавление нового отдела"""
    context = {
        'page_title': 'Добавить отдел',
        'page_description': 'Создание нового отдела в организационной структуре'
    }
    return render(request, 'hr_app/department_form.html', context)


def department_detail(request, department_id):
    """Детальная информация об отделе"""
    context = {
        'page_title': 'Информация об отделе',
        'page_description': 'Подробная информация о выбранном отделе и его сотрудниках',
        'department_id': department_id
    }
    return render(request, 'hr_app/department_detail.html', context)


def department_edit(request, department_id):
    """Редактирование информации об отделе"""
    context = {
        'page_title': 'Редактировать отдел',
        'page_description': 'Изменение информации об отделе',
        'department_id': department_id
    }
    return render(request, 'hr_app/department_form.html', context)


def department_delete(request, department_id):
    """Удаление отдела"""
    return JsonResponse({'status': 'success', 'message': 'Отдел удален'})


# ==================== Отпуск (Vacation) 视图 ====================

def vacation_list(request):
    """Список отпусков"""
    context = {
        'page_title': 'Список отпусков',
        'page_description': 'Просмотр и управление заявками на отпуск'
    }
    return render(request, 'hr_app/vacation_list.html', context)


def vacation_add(request):
    """Добавление новой заявки на отпуск"""
    context = {
        'page_title': 'Подать заявку на отпуск',
        'page_description': 'Создание новой заявки на отпуск'
    }
    return render(request, 'hr_app/vacation_form.html', context)


def vacation_detail(request, vacation_id):
    """Детальная информация об отпуске"""
    context = {
        'page_title': 'Информация об отпуске',
        'page_description': 'Подробная информация о заявке на отпуск',
        'vacation_id': vacation_id
    }
    return render(request, 'hr_app/vacation_detail.html', context)


def vacation_edit(request, vacation_id):
    """Редактирование заявки на отпуск"""
    context = {
        'page_title': 'Редактировать заявку на отпуск',
        'page_description': 'Изменение информации о заявке на отпуск',
        'vacation_id': vacation_id
    }
    return render(request, 'hr_app/vacation_form.html', context)


def vacation_delete(request, vacation_id):
    """Удаление заявки на отпуск"""
    return JsonResponse({'status': 'success', 'message': 'Заявка на отпуск удалена'})


def vacation_approve(request, vacation_id):
    """Утверждение заявки на отпуск"""
    return JsonResponse({'status': 'success', 'message': 'Отпуск утвержден'})


def vacation_reject(request, vacation_id):
    """Отклонение заявки на отпуск"""
    return JsonResponse({'status': 'success', 'message': 'Отпуск отклонен'})