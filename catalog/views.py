from django.shortcuts import render, get_object_or_404, redirect
from .models import Furniture, Order
from .forms import OrderForm

def catalog_view(request):
    furniture_list = Furniture.objects.all()
    return render(request, 'catalog.html', {'furniture_list': furniture_list})

def product_detail(request, pk):
    item = get_object_or_404(Furniture, pk=pk)
    return render(request, 'product_detail.html', {'item': item})

def add_to_cart(request, pk):
    cart = request.session.get('cart', {})
    cart[str(pk)] = cart.get(str(pk), 0) + 1
    request.session['cart'] = cart
    return redirect('cart_detail')

def cart_detail(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_price = 0
    
    for pk, quantity in cart.items():
        item = get_object_or_404(Furniture, pk=pk)
        item.quantity = quantity
        item.total_price = item.price * quantity
        total_price += item.total_price
        cart_items.append(item)
        
    return render(request, 'cart.html', {'cart_items': cart_items, 'total_price': total_price})

def checkout(request):
    cart = request.session.get('cart', {})
    total_price = 0
    
    # Считаем итоговую сумму
    for pk, quantity in cart.items():
        item = get_object_or_404(Furniture, pk=pk)
        total_price += item.price * quantity

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.total_price = total_price # Записываем сумму в заказ
            order.save()
            request.session['cart'] = {} # Очищаем корзину после заказа
            return render(request, 'checkout_success.html', {'order': order})
    else:
        form = OrderForm()

    return render(request, 'checkout.html', {'form': form, 'total_price': total_price})