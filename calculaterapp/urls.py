from django.urls import path
from . import views

urlpatterns = [
   path('getaddition/', views.getaddition, name='getaddition'),
    path('addition/', views.addition, name='Addition'),    
    path('substaractionpage/', views.substractionpage, name='substractionpage'),
    path('substraction/', views.substraction, name='Substaction'),
    path("getmultiplication/", views.getmultiplication, name="getmultiplication"),
    path("multiplication/", views.multiplication, name="Multiplication"),
    path("getdivision/", views.getdivision, name="getdivision"),
    path("Division/", views.division, name="Division"), 
    path("floorgetdivision/", views.getfloordivision, name="getfloordivision"),   
    path("floordivision/", views.floordivision, name="Floordivision"),
    path("getmodulo/", views. getmodulo, name="getmodulo"),
    path("modulo/", views. modulo, name="Modulo"),
    path("getexponential/", views. getexponential, name="getexponential"),
    path("Exponential/", views. exponential, name="Exponential"),
    
]
    
