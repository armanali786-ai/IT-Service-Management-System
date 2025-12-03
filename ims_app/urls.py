from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('pricing/', views.pricing, name='pricing'),
    path('company-register/', views.company_register, name='company_register'),
    path('company-login/', views.company_login, name='company_login'),
    path('company-logout/', views.company_logout, name='company_logout'),
    path('company-dashboard/', views.company_dashboard, name='company_dashboard'),
    path('create-razorpay-order/', views.create_razorpay_order, name='create_razorpay_order'),
    path('payment-success/', views.payment_success, name='payment_success'),
    path('add-staff-user/', views.add_staff_user, name='add_staff_user'),
    path('delete-staff-user/<int:user_id>/', views.delete_staff_user, name='delete_staff_user'),
    path('staff-login/', views.staff_login, name='staff_login'),
    path('staff-logout/', views.staff_logout, name='staff_logout'),
    path('employee-dashboard/', views.employee_dashboard, name='employee_dashboard'),
    path('manager-dashboard/', views.manager_dashboard, name='manager_dashboard'),
    path('isd-dashboard/', views.isd_dashboard, name='isd_dashboard'),
    path('assign-ticket/<int:ticket_id>/', views.assign_ticket, name='assign_ticket'),
    path('update-ticket/<int:ticket_id>/', views.update_ticket, name='update_ticket'),
]
