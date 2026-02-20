from django.urls import path
from . import views
from django.contrib import admin
from django.urls import path, include
from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('book/', views.book_service, name='book'),
    path('logout/', views.logout_user, name='logout')

]
