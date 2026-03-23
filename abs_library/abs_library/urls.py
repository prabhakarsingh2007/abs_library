from django.contrib import admin
from django.urls import path, include
from library import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('branches/', views.branches, name='branches'),
    path('facilities/', views.facilities, name='facilities'),
    path('booking/', views.booking, name='booking'),
    path('contact/', views.contact, name='contact'),
    path('get-seats/', views.get_seats, name='get_seats'),
]