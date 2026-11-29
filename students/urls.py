from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_home, name='student_home'),
    path('register/', views.student_register, name='student_register'),
] 
# path('', views.student_home, name='student_home'):
# - '' means the root of this app's URL.
# - views.student_home is the function to execute.
# - name gives this URL a reusable name.