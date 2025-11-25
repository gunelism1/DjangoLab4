from django.shortcuts import render

def home(request):
    """
    Ana səhifə view funksiyası.
    
    Bu funksiya HTTP GET sorğusunu qəbul edir və
    home.html şablonunu render edərək cavab qaytarır.
    
    Args:
        request: Django HTTP request obyekti
        
    Returns:
        HttpResponse: Render edilmiş HTML səhifə
    """
    # Context - template-ə göndəriləcək məlumatlar
    context = {
        'page_title': 'Ana Səhifə',
        'description': 'Django Laboratoriya İşi №4 - MVT Arxitekturası',
        'author': 'Tələbə Adı',
        'year': 2025
    }
    
    # render() funksiyası 3 parametr qəbul edir:
    # 1. request obyekti
    # 2. template faylının yolu
    # 3. context dictionary (optional)
    return render(request, 'myapp/home.html', context)
