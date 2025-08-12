from django.urls import path
from . import views

urlpatterns = [
    path('',views.welcome,name="welcome"),
    path('add/<int:a>/<int:b>/', views.addition,name="addition"),
    path('sub/',views.substraction,name="substraction"),
    path('multi/',views.multiplication,name="multiplication"),
    path('div/',views.division,name="division")


]
