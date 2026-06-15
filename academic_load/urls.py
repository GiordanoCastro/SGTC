from django.contrib import admin
from django.urls import path, include
from advising import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('estudiante/<str:rut>/', views.student_advising, name='student_advising'),
]
