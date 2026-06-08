from django.shortcuts import render
from items.models import Category, Items

def index(request):

    items = Items.objects.filter(is_sold=False)
    categories = Category.objects.all()
    
    return render(request, 'core/index.html', {
        'categories': categories,
        'items': items
    })

def contact(request):
    return render(request, 'core/contact.html')
