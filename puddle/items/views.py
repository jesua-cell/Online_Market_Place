from django.shortcuts import get_object_or_404, render
from .models import Items

def detail(request, pk):
    item = get_object_or_404(Items, pk=pk)
    return render(request, 'Item/detail.html', {
        'item': item
    })
