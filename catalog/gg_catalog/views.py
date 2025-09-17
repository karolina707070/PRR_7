from django.shortcuts import render
from django.db.models import Q
from .models import Catalog


def index(request):
    catalogs = Catalog.objects.all()
    return render(request, 'index.html', {'catalogs': catalogs})

# Определение поиска недвижимости
def estate_search(request):
    query = request.GET.get('q', '').strip()

    if query:
        catalogs = Catalog.objects.filter( # Фильтрация объектов Catalog по адресу
            Q(address__icontains=query)  # Использование Q-объекта для поиска по подстроке в поле address
        )
    else:
        catalogs = Catalog.objects.all()

    return render(request, 'index.html', {
        'catalogs': catalogs,
        'search_query': query
    })