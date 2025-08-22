from django.contrib import admin
from django.urls import path
from booking import views   # 👈 import views from your app

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('login/', views.login_page, name='login'),
    path('register/', views.register_page, name='register'),
    path('admin-login/', views.admin_login, name='admin_login'),
    path("register/", views.register_view, name="register"),
]
