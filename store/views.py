from urllib.parse import quote
from django.conf import settings
from django.contrib import messages
from django.http import Http404
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from .catalog import PRODUCTS, get_product

def cart_data(request):
    raw = request.session.get("cart", {})
    items, total = [], 0
    for slug, qty in raw.items():
        product = get_product(slug)
        if product and isinstance(qty, int) and 1 <= qty <= 99:
            line = product["price"] * qty
            items.append({"product": product, "qty": qty, "line_total": line})
            total += line
    return items, total

def home(request):
    return render(request, "store/home.html", {"products": PRODUCTS})

def product_detail(request, slug):
    product = get_product(slug)
    if not product:
        raise Http404("Produto não encontrado")
    return render(request, "store/product.html", {"product": product})

@require_POST
def add_to_cart(request, slug):
    if not get_product(slug):
        raise Http404("Produto não encontrado")
    cart = request.session.get("cart", {})
    cart[slug] = min(int(cart.get(slug, 0)) + 1, 99)
    request.session["cart"] = cart
    messages.success(request, "Produto adicionado ao carrinho.")
    return redirect("cart")

@require_POST
def remove_from_cart(request, slug):
    cart = request.session.get("cart", {})
    cart.pop(slug, None)
    request.session["cart"] = cart
    return redirect("cart")

def cart(request):
    items, total = cart_data(request)
    return render(request, "store/cart.html", {"items": items, "total": total})

def checkout(request):
    items, total = cart_data(request)
    if not items:
        messages.info(request, "Seu carrinho está vazio.")
        return redirect("home")
    lines = ["Olá! Quero solicitar este pedido:"]
    for item in items:
        p = item["product"]
        lines.append(f'{item["qty"]}x {p["name"]} - R$ {item["line_total"]:.2f}')
    lines.append(f"Total: R$ {total:.2f}")
    number = settings.WHATSAPP_NUMBER
    url = f"https://wa.me/{number}?text={quote(chr(10).join(lines))}" if number else ""
    return render(request, "store/checkout.html", {"whatsapp_url": url, "total": total})
