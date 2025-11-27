from django.shortcuts import render, redirect
from .models import Videocard, Cart
from django.http import HttpResponse
from django.db.models import Max,Sum
from django.db import connection

# Create your views here.
def add_videocards(request):
    videocard = Videocard.objects.bulk_create([
        Videocard(name='GTX770',price = 7300,description='Супер пупер мощная видеокарта, производитель Asus',image='static/my_app/images/GTX770.jpg',available=0),
        Videocard(name='GTX1050',price = 12000,description='Супер пупер мощная видеокарта, производитель Inno3D',image='static/my_app/images/GTX1050.jpg',available=1),
        Videocard(name='RTX2060', price=25000, description='Супер пупер мощная видеокарта, производитель Inno3D', image='static/my_app/images/RTX2060.jpg', available=1),
        Videocard(name='RTX3060TI', price=40000, description='Супер пупер мощная видеокарта, производитель MSI', image='static/my_app/images/RTX3060TI.jpg', available=1),
        Videocard(name='RTX3050', price=32000, description='Супер пупер мощная видеокарта, производитель RNY', image='static/my_app/images/RTX3050.jpg', available=0),
    ])
    return HttpResponse('Данные успешно добавлены')

def remove_all(request):
    videocards = Videocard.objects.all()
    videocards.delete()
    return redirect('remove_all')

def catalog(request):
    videocards = Videocard.objects.all()
    cart_items_count = Cart.objects.count()
    return render(request, 'catalog.html', {'videocards': videocards, 'cart_items_count': cart_items_count})

def card(request):
    id = request.GET.get('id', 0)
    try:
        id = int(id)
        if id > 0:
            videocard = Videocard.objects.get(id=id)
            return render(request, 'card.html', {'videocard': videocard})
        else:
            return HttpResponse('id некорректный, карточку товара отобразить невозможно!')
    except (ValueError, Videocard.DoesNotExist):
        return HttpResponse('id некорректный или товар не найден!')

def add_to_cart(request, videocard_id):
    videocard = Videocard.objects.get(id = videocard_id)

    Cart.objects.create(
        name=videocard.name,
        price=videocard.price,
        image=videocard.image
    )
    return redirect('cart')

def remove_from_cart(request, cart_item_id):
    cart_item = Cart.objects.get(id=cart_item_id)
    cart_item.delete()
    return redirect('cart')

def cart_view(request):
    cart_items = Cart.objects.all()
    total_price = sum(item.price for item in cart_items)

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })
