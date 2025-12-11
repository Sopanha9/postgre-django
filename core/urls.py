from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_product, name='index'),
    path('student/', views.studentList, name='student'),
]