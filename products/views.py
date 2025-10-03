from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Product
from .forms import ProductForm
from accounts.decorators import staff_required, admin_required
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages



def product_list(request):
    products = Product.objects.all()
    return render(request, "products/product_list.html", {"products": products})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "products/product_detail.html", {"product": product})


@staff_required
def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Product added successfully!")
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "products/product_form.html", {"form": form})


@staff_required
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully!")
            return redirect("product_detail", pk=pk)
    else:
        form = ProductForm(instance=product)
    return render(request, "products/product_form.html", {"form": form})



@admin_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    messages.warning(request, "Product deleted successfully.")
    return redirect("product_list")

def can_add_product(user):
    return user.is_authenticated and (
        user.is_superuser or user.is_staff or getattr(user, "role", "").lower() == "manager"
    )

@user_passes_test(can_add_product, login_url="accounts:login")
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Product added successfully! 🎉")
            return redirect("product_list")
        else:
            messages.error(request, "There was an error adding the product.")
    else:
        form = ProductForm()
    return render(request, "products/add_product.html", {"form": form})

