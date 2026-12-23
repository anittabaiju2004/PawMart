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

    #Url for seller register page
    path('seller_register/', views.seller_register, name='seller_register'),

    #Url for login page
    path('login/', views.login, name='login'),

    #Url for dashboard page
    path('dashboard/', views.dashboard, name='dashboard'),

    #Url for logout page
    path('logout/', views.logout, name='logout'),


    path('pending-sellers/', views.pending_sellers, name='pending_sellers'),

    path('approve-seller/<int:id>/', views.approve_seller, name='approve_seller'),

    path('reject-seller/<int:id>/', views.reject_seller, name='reject_seller'),

    path('approved-sellers/', views.approved_sellers, name='approved_sellers'),
    
    path('rejected-sellers/', views.rejected_sellers, name='rejected_sellers'),
]