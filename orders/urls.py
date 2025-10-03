from django.urls import path
from . import views

urlpatterns = [
    path("cart/", views.cart_detail, name="cart_detail"),
    path("cart/add/<int:product_id>/", views.add_to_cart, name="add_to_cart"),

    # Manager-only dashboard
    path("dashboard/", views.orders_dashboard, name="orders_dashboard"),
    path("dashboard/update-status/<int:order_id>/", views.update_order_status, name="update_order_status"),
    path("orders/", views.order_list, name="order_list"),
]
