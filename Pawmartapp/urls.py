from django.urls import path
from . import views
from .views import *
urlpatterns = [

    # Url for index page
    path('',views.index,name='index'),

    #Url for about page
    path('about/', views.about, name='about'),
    
    #Url for register page
    path('register/', views.register, name='register'),

    #Url for login page
    path('login/', views.login, name='login'),

    #Url for dashboard page
    path('dashboard/', views.dashboard, name='dashboard'),

    #Url for logout page
    path('logout/', views.logout, name='logout'),
]