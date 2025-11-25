"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path, include

urlpatterns = [
    # Admin panel
    path('admin/', admin.site.urls),
    
    # Tətbiq URL-lərini daxil edirik
    # '' : Ana URL-dən başlayır
    # include() : myapp.urls faylındakı bütün URL-ləri daxil edir
    path('', include('myapp.urls')),
]

"""
URL Routing necə işləyir:

1. İstifadəçi http://127.0.0.1:8000/ açır
2. Django myproject/urls.py faylına baxır
3. '' pattern-i tapır və myapp.urls-ə yönləndirir
4. myapp/urls.py faylında '' pattern-i tapır
5. views.home funksiyası çağrılır
6. home.html render olunur və göstərilir
"""