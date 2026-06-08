from django.shortcuts import get_object_or_404, render
from .models import Items

def detail(request, pk):
    item = get_object_or_404(Items, pk=pk)
    related_items = Items.objects.filter(category=item.category, is_sold=False).exclude(pk=pk)[0:3]
    return render(request, 'Item/detail.html', {
        'item': item, 
        'related_items': related_items
    })
