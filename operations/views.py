from django.shortcuts import render
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect
from .models import Stock, Purchase, Sale
from .forms import StockForm, PurchaseForm, SaleForm,StockUpdateForm
from store.models import Product
from django.views.generic import UpdateView
from store.forms import ProductForm

# ===========================
# STOCK VIEWS
# ===========================

class StockListView(ListView):
    model = Stock
    template_name = "operations/stock_list.html"
    context_object_name = "stocks"


class StockCreateView(CreateView):
    model = Stock
    form_class = StockForm
    template_name = "operations/stock_form.html"
    success_url = reverse_lazy('stock_list')

    def form_valid(self, form):
        messages.success(self.request, "Stock updated successfully!")
        return super().form_valid(form)


# ===========================
# PURCHASE VIEWS
# ===========================

class PurchaseListView(ListView):
    model = Purchase
    template_name = "operations/purchase_list.html"
    context_object_name = "purchases"
    ordering = ['-purchase_date']


class PurchaseCreateView(CreateView):
    model = Purchase
    form_class = PurchaseForm
    template_name = "operations/purchase_form.html"
    success_url = reverse_lazy('purchase_list')

    def form_valid(self, form):
        purchase = form.save(commit=False)
        purchase.save()

        # Update Stock
        stock, created = Stock.objects.get_or_create(
            product=purchase.product,
            defaults={'warehouse_id': 1, 'quantity': 0}
        )
        stock.quantity += purchase.quantity
        stock.save()

        messages.success(self.request, f"Purchase added successfully! Stock updated: {stock.quantity} units.")
        return super().form_valid(form)


# ===========================
# STORE PRODUCT LIST
# ===========================

class StoreProductListView(ListView):
    model = Product
    template_name = "operations/store_product_list.html"
    context_object_name = "products"

    def get_queryset(self):
        # Prefetch related stock to avoid N+1 queries
        return Product.objects.prefetch_related('stock_items').all()


# ===========================
# SALE VIEWS
# ===========================

class SaleListView(ListView):
    model = Sale
    template_name = "operations/sale_list.html"
    context_object_name = "sales"
    ordering = ['-sale_date']



def update_product_quantity(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == "POST":
        action = request.POST.get("action")
        if action == "increase":
            product.quantity += 1
        elif action == "decrease" and product.quantity > 0:
            product.quantity -= 1
        product.save()
        messages.success(request, f"{product.name} quantity updated to {product.quantity}.")

    return redirect(request.META.get('HTTP_REFERER', '/'))


class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = "store/product_update.html"
    success_url = reverse_lazy('product_list')

    def form_valid(self, form):
        product = form.save()
        messages.success(self.request, f"{product.name} updated successfully!")
        return super().form_valid(form)

def purchase_list_view(request):
    purchases = Purchase.objects.all().order_by('-purchase_date')
    products = Product.objects.all()  # For updating stock

    if request.method == "POST":
        product_id = request.POST.get("product_id")
        action = request.POST.get("action")
        product = get_object_or_404(Product, id=product_id)

        if action == "increase":
            product.quantity += 1
        elif action == "decrease" and product.quantity > 0:
            product.quantity -= 1
        product.save()
        messages.success(request, f"{product.name} quantity updated to {product.quantity}.")
        return redirect('purchase_list')

    context = {
        "purchases": purchases,
        "products": products,
    }
    return render(request, "operations/purchase_list.html", context)