from django.urls import path
from . import views

app_name = 'timetable'

urlpatterns = [
    path('', views.timetable_list, name='list'),
    path('manage/', views.manage_resources, name='manage'),
    path('add/', views.entry_create, name='entry_create'),
    path('<int:pk>/edit/', views.entry_edit, name='entry_edit'),
    path('<int:pk>/delete/', views.entry_delete, name='entry_delete'),
    path('login/', views.admin_login, name='login'),
    path('logout/', views.admin_logout, name='logout'),
]
