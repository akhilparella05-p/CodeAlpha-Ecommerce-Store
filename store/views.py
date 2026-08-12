import json

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required

from .models import Product, Order


def home(request):
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')

    products = Product.objects.all()

    if query:
        products = products.filter(name__icontains=query)

    if category:
        products = products.filter(category__iexact=category)

    categories = Product.objects.values_list(
        'category',
        flat=True
    ).distinct()

    return render(
        request,
        'store/home.html',
        {
            'products': products,
            'query': query,
            'category': category,
            'categories': categories
        }
    )


def cart(request):
    return render(request, 'store/cart.html')


def product_detail(request, product_id):
    product = get_object_or_404(
        Product,
        id=product_id
    )

    return render(
        request,
        'store/product_detail.html',
        {'product': product}
    )


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/login/')

    else:
        form = UserCreationForm()

    return render(
        request,
        'store/register.html',
        {'form': form}
    )


@login_required
def checkout(request):

    if request.method == 'POST':

        cart_data = json.loads(
            request.POST.get('cart_data', '[]')
        )

        for item in cart_data:

            product = get_object_or_404(
                Product,
                name=item['name']
            )

            quantity = int(
                item.get('quantity', 1)
            )

            if quantity <= 0:
                continue

            if product.stock < quantity:
                return redirect('/cart/')

            total_price = product.price * quantity

            Order.objects.create(
                user=request.user,
                product=product,
                quantity=quantity,
                total_price=total_price,
                status='Pending'
            )

            product.stock -= quantity
            product.save()

        return redirect('/my-orders/')

    return render(
        request,
        'store/checkout.html'
    )


@login_required
def my_orders(request):

    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'store/my_orders.html',
        {'orders': orders}
    )