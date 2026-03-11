from django.urls import path
from . import views



urlpatterns = [
    
    path('courses/', views.courses, name='courses'),
    path('trainers/', views.trainers, name='trainers'),
    path('students/', views.students, name = 'students'),
    
    path('students/view/<int:pk>/', views.student_detail, name='student_detail'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/edit/<int:pk>/', views.student_update, name='student_edit'),
    path('students/delete/<int:pk>/', views.student_delete, name='student_delete'),
]
 