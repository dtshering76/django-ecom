from django.shortcuts import render,get_object_or_404
from store.models import Product
from django.http import JsonResponse
from cart.cart import Cart

# Create your views here.
def cart_summary(request):
    cart = Cart(request)
    products = cart.get_prods()
    return render(request, 'cart/cart_summary.html',{'products':products,'cart':cart})

def cart_add(request, pk):
    if request.method == 'POST':
        cart = Cart(request)
        product = get_object_or_404(Product, pk=pk)
        
        cart.add(product=product)
        
        # Get total quantity in cart
        total_quantity = sum(item['quantity'] for item in cart)
        
        return JsonResponse({
            'product_name': product.name,
            'quantity': total_quantity
        })
    

def cart_update(request, pk):
    return render(request, 'cart/cart_update.html')
def cart_delete(request, pk):
    return render(request, 'cart/cart_delete.html')