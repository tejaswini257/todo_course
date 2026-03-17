"""
URL configuration for to_do project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    #add task
    path('add/', views.addTask, name='addTask'),
    #Mark as done
    path('mark_as_done/<int:pk>', views.mark_as_done, name='mark_as_done'),
    # Mark as undone
    path('mark_as_undone/<int:pk>', views.mark_as_undone, name='mark_as_undone'),
    #Edit Feature
    path('edit_task/<int:pk>/', views.edit_task,name='edit_task'),
    #delete task
    path('delete_tasl/<int:pk>/', views.delete_task, name='delete_task')

]
