from django.urls import path
from . import views

urlpatterns = [
    # 首页 - 应用程序页面列表
    path('', views.app_page_list, name='app_page_list'),

    # Сотрудник (Employee) 路由
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.employee_add, name='employee_add'),
    path('employees/<int:employee_id>/', views.employee_detail, name='employee_detail'),
    path('employees/<int:employee_id>/edit/', views.employee_edit, name='employee_edit'),
    path('employees/<int:employee_id>/delete/', views.employee_delete, name='employee_delete'),

    # Отдел (Department) 路由
    path('departments/', views.department_list, name='department_list'),
    path('departments/add/', views.department_add, name='department_add'),
    path('departments/<int:department_id>/', views.department_detail, name='department_detail'),
    path('departments/<int:department_id>/edit/', views.department_edit, name='department_edit'),
    path('departments/<int:department_id>/delete/', views.department_delete, name='department_delete'),

    # Отпуск (Vacation) 路由
    path('vacations/', views.vacation_list, name='vacation_list'),
    path('vacations/add/', views.vacation_add, name='vacation_add'),
    path('vacations/<int:vacation_id>/', views.vacation_detail, name='vacation_detail'),
    path('vacations/<int:vacation_id>/edit/', views.vacation_edit, name='vacation_edit'),
    path('vacations/<int:vacation_id>/delete/', views.vacation_delete, name='vacation_delete'),
    path('vacations/<int:vacation_id>/approve/', views.vacation_approve, name='vacation_approve'),
    path('vacations/<int:vacation_id>/reject/', views.vacation_reject, name='vacation_reject'),
]