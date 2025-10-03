from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from products.models import Product
from .models import Order, OrderItem

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    order, created = Order.objects.get_or_create(user=request.user, status="pending")


    item, created = OrderItem.objects.get_or_create(order=order, product=product)
    if not created:
        item.quantity += 1
        item.save()

    if request.htmx:
        return render(request, "orders/cart_snippet.html", {"order": order})

    return redirect("cart_detail")


@login_required
def cart_detail(request):
    order = Order.objects.filter(user=request.user, status="pending").first()
    return render(request, "orders/cart_detail.html", {"order": order})

def is_manager(user):
    return user.is_authenticated and user.role == "manager"

@user_passes_test(is_manager)
def orders_dashboard(request):
    orders = Order.objects.all().select_related("user").prefetch_related("items__product")
    return render(request, "orders/orders_dashboard.html", {"orders": orders})

@user_passes_test(is_manager)
def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    new_status = request.POST.get("status")
    if new_status:
        order.status = new_status
        order.save()
        return HttpResponse(new_status)
    return HttpResponse(order.status)

def order_list(request):
    orders = Order.objects.all()
    return render(request, "orders/order_list.html", {"orders": orders})
