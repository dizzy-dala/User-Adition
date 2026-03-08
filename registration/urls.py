from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.user_list, name='user_list'),
    path('Add/', views.AddUser, name='add_user'),
    path('Edit/<int:id>/', views.EditUser, name='edit_user'),
    path('Delete/<int:id>/', views.DeleteUser, name='delete_user'),
    path('View/<int:id>/', views.ViewUser, name='view_user'),

    # authentication
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]