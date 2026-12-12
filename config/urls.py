from django.urls import path
from store import views

urlpatterns = [
    path("", views.home, name="home"),
    path("produto/<slug:slug>/", views.product_detail, name="product_detail"),
    path("carrinho/", views.cart, name="cart"),
    path("carrinho/adicionar/<slug:slug>/", views.add_to_cart, name="add_to_cart"),
    path("carrinho/remover/<slug:slug>/", views.remove_from_cart, name="remove_from_cart"),
    path("finalizar/", views.checkout, name="checkout"),
]
