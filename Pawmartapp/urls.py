from django.urls import path
from . import views
from .views import *
urlpatterns = [
    #Url for index page
    path('',views.index,name='index'),

    #Url for about page
    path('about/', views.about, name='about'),
    
    #Url for register page
    path('register/', views.register, name='register'),
]