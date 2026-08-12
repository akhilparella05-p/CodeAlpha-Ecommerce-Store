from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from .views import (
    home,
    cart,
    product_detail,
    register,
    checkout,
    my_orders
)

urlpatterns = [

    path(
        '',
        home,
        name='home'
    ),

    path(
        'cart/',
        cart,
        name='cart'
    ),

    path(
        'product/<int:product_id>/',
        product_detail,
        name='product_detail'
    ),

    path(
        'register/',
        register,
        name='register'
    ),

    path(
        'login/',
        LoginView.as_view(
            template_name='store/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        LogoutView.as_view(),
        name='logout'
    ),

    path(
        'checkout/',
        checkout,
        name='checkout'
    ),

    path(
        'my-orders/',
        my_orders,
        name='my_orders'
    ),
]