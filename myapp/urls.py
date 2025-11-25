from django.urls import path
from . import views

# Tətbiq adı - namespace yaratmaq üçün
app_name = 'myapp'

# URL patterns
urlpatterns = [
    # Ana səhifə
    # path(route, view, name)
    path('', views.home, name='home'),
]

"""
URL Pattern izahı:
- '' : Boş string - root URL (http://127.0.0.1:8000/)
- views.home : Bu URL-ə gələn sorğular home() funksiyasına göndərilir
- name='home' : Bu URL-ə 'home' adı verilir (template-də istifadə üçün)

Template-də istifadəsi:
<a href="{% url 'myapp:home' %}">Ana Səhifə</a>
"""
