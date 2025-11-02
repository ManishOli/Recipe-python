from django.contrib import admin
from django.urls import path

from Recipe_app import views

urlpatterns = [
    path('', views.Recipe_list, name="Recipe_list"),
    path('create/',views.Recipe_create, name="Recipe_create"),
    path('delete/<int:pk>/',views.delete_recipe, name="delete_recipe"),
    path('detail/<int:pk>/',views.Recipe_detail, name="Recipe_detail"),
    path('update/<int:pk>/',views.Update_recipe, name="Update_recipe"),
]