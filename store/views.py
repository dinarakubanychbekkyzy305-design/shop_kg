import stripe
from django.conf import settings
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Order
from .models import Product, Category
from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer
from rest_framework import viewsets
from .models import Category
from .serializers import CategorySerializer




def product_list(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'store/product_list.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'store/product_detail.html', {'product': product})

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        del cart[str(product_id)]
    request.session['cart'] = cart
    return redirect('cart')


def cart(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0

    for product_id, quantity in cart.items():
        product = Product.objects.get(id=product_id)
        product.quantity = quantity
        product.sum = product.price * quantity
        total += product.sum
        products.append(product)

    return render(request, 'store/cart.html', {
        'products': products,
        'total': total
    })

def order_create(request):
    cart = request.session.get('cart', {})
    total = 0

    for product_id, qty in cart.items():
        product = Product.objects.get(id=product_id)
        total += product.price * qty

    Order.objects.create(
        user=request.user if request.user.is_authenticated else None,
        total=total
    )

    request.session['cart'] = {}
    return render(request, 'store/order_success.html')

def search(request):
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')  # вот это новое

    products = Product.objects.all()

    if query:
        products = products.filter(name__icontains=query)  # уже есть

    if category_id:  # новый фильтр по категории
        products = products.filter(category_id=category_id)

    categories = Category.objects.all()  # чтобы заполнить выпадающий список

    return render(request, 'store/search.html', {
        'products': products,
        'categories': categories,
        'query': query,
        'selected_category': category_id,  # для отображения выбранного
    })
def product_list(request):
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')

    products = Product.objects.all().order_by('-created_at')

    if query:
        products = products.filter(name__icontains=query)

    if category_id:
        products = products.filter(category_id=category_id)

    categories = Category.objects.all()

    return render(request, 'store/product_list.html', {
        'products': products,
        'categories': categories,
        'query': query,
        'selected_category': category_id,
    })

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer



stripe.api_key = settings.STRIPE_SECRET_KEY