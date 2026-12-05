from django.urls import path
from . import views


urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('create/', views.create_ticket, name='create_ticket'),
    path('my-tickets/', views.my_tickets, name='my_tickets'),
    path('ticket/<int:ticket_id>/', views.ticket_detail, name='ticket_detail'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('update-ticket/<int:ticket_id>/', views.update_ticket, name='update_ticket'),
    path(
    'staff-dashboard/',
    views.staff_dashboard,
    name='staff_dashboard'
),

path(
    'staff-update-ticket/<int:ticket_id>/',
    views.staff_update_ticket,
    name='staff_update_ticket'
),
path('logout/', views.logout_view, name='logout'),
path('', views.home, name='home'),
]