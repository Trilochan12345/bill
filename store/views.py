from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Supplier, Product, PurchaseOrder, PurchaseItem, Warehouse, Stock, StockMovement,ProductCategory
from .forms import (
    SupplierForm, ProductForm, PurchaseOrderForm, PurchaseItemForm,
    WarehouseForm, StockForm, StockMovementForm,ProductCategoryForm
)
from django.views.generic import DetailView
from django.urls import reverse_lazy
from django.contrib.auth import authenticate, login, logout
from django.views import View
# ==========================
# DASHBOARD
# ==========================
def dashboard(request):
    context = {
        "supplier_count": Supplier.objects.count(),
        "product_count": Product.objects.count(),
        "warehouse_count": Warehouse.objects.count(),
        "stock_total": Stock.objects.count(),
    }
    return render(request, "index.html", context)


# ==========================
# SUPPLIER VIEWS
# ==========================
class SupplierListView(ListView):
    model = Supplier
    template_name = "store/supplier_list.html"
    context_object_name = "suppliers"


class SupplierCreateView(CreateView):
    model = Supplier
    form_class = SupplierForm
    template_name = "store/supplier_form.html"
    success_url = "/suppliers/"

    def form_valid(self, form):
        messages.success(self.request, "Supplier created successfully!")
        return super().form_valid(form)


class SupplierUpdateView(UpdateView):
    model = Supplier
    form_class = SupplierForm
    template_name = "store/supplier_form.html"
    success_url = "/suppliers/"

    def form_valid(self, form):
        messages.success(self.request, "Supplier updated successfully!")
        return super().form_valid(form)


class SupplierDeleteView(DeleteView):
    model = Supplier
    template_name = "store/supplier_confirm_delete.html"
    success_url = "/suppliers/"

class ProductCategoryListView(ListView):
    model = ProductCategory
    template_name = "store/category_list.html"
    context_object_name = "categories"


class ProductCategoryCreateView(CreateView):
    model = ProductCategory
    form_class = ProductCategoryForm
    template_name = "store/category_form.html"
    success_url = reverse_lazy('category_list')

    def form_valid(self, form):
        messages.success(self.request, "Category created successfully!")
        return super().form_valid(form)

def category_edit(request, id):
    category = get_object_or_404(Category, id=id)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'category_form.html', {'form': form})

def category_delete(request, id):
    category = get_object_or_404(Category, id=id)
    category.delete()
    messages.success(request, f"Category '{category.name}' has been deleted.")
    return redirect('category_list')  # Redirect to your category list page
# ==========================
# PRODUCT VIEWS
# ==========================
class ProductListView(ListView):
    model = Product
    template_name = "store/product_list.html"
    context_object_name = "products"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = ProductCategory.objects.all()
        return context

class ProductDetailView(DetailView):
    model = Product
    template_name = "store/product_detail.html"
    context_object_name = "product"

class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = "store/product_add.html"
    success_url = reverse_lazy('product_list')  # Your product listing page URL

    def form_valid(self, form):
        # Check if a product with the same name and supplier exists
        product_name = form.cleaned_data.get('name')
        supplier = form.cleaned_data.get('supplier')
        existing_product = Product.objects.filter(name=product_name, supplier=supplier).first()

        if existing_product:
            # Update existing product quantity and other fields
            existing_product.quantity += form.cleaned_data.get('quantity', 0)
            existing_product.cost_price = form.cleaned_data.get('cost_price')
            existing_product.selling_price = form.cleaned_data.get('selling_price')
            if form.cleaned_data.get('image'):
                existing_product.image = form.cleaned_data.get('image')
            existing_product.save()
            messages.success(self.request, "Existing product updated successfully!")
            return redirect(self.success_url)
        else:
            # Save new product
            messages.success(self.request, "Product added successfully!")
            return super().form_valid(form)


class stockProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = "store/stockproduct_add.html"
    success_url = reverse_lazy('stock_list')  # Your product listing page URL

    def form_valid(self, form):
        # Check if a product with the same name and supplier exists
        product_name = form.cleaned_data.get('name')
        supplier = form.cleaned_data.get('supplier')
        existing_product = Product.objects.filter(name=product_name, supplier=supplier).first()

        if existing_product:
            # Update existing product quantity and other fields
            existing_product.quantity += form.cleaned_data.get('quantity', 0)
            existing_product.cost_price = form.cleaned_data.get('cost_price')
            existing_product.selling_price = form.cleaned_data.get('selling_price')
            if form.cleaned_data.get('image'):
                existing_product.image = form.cleaned_data.get('image')
            existing_product.save()
            messages.success(self.request, "Existing product updated successfully!")
            return redirect(self.success_url)
        else:
            # Save new product
            messages.success(self.request, "Product added successfully!")
            return super().form_valid(form)


class sellProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = "store/sellproduct_add.html"
    success_url = reverse_lazy('stock_list')  # Your product listing page URL

    def form_valid(self, form):
        # Check if a product with the same name and supplier exists
        product_name = form.cleaned_data.get('name')
        supplier = form.cleaned_data.get('supplier')
        existing_product = Product.objects.filter(name=product_name, supplier=supplier).first()

        if existing_product:
            # Update existing product quantity and other fields
            existing_product.quantity -= form.cleaned_data.get('quantity', 0)
            existing_product.cost_price = form.cleaned_data.get('cost_price')
            existing_product.selling_price = form.cleaned_data.get('selling_price')
            if form.cleaned_data.get('image'):
                existing_product.image = form.cleaned_data.get('image')
            existing_product.save()
            messages.success(self.request, "Existing product updated successfully!")
            return redirect(self.success_url)
        else:
            # Save new product
            messages.success(self.request, "Product added successfully!")
            return super().form_valid(form)


class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = "store/product_form.html"
    success_url = "/products/"

    def form_valid(self, form):
        messages.success(self.request, "Product updated successfully!")
        return super().form_valid(form)


class ProductDeleteView(DeleteView):
    model = Product
    template_name = "store/product_confirm_delete.html"
    success_url = "/products/"


# ==========================
# PURCHASE ORDER VIEWS
# ==========================
class PurchaseOrderListView(ListView):
    model = PurchaseOrder
    template_name = "store/purchaseorder_list.html"
    context_object_name = "orders"


@transaction.atomic
def create_purchase_order(request):
    """Create a new purchase order with inline items."""
    if request.method == "POST":
        order_form = PurchaseOrderForm(request.POST)
        item_count = int(request.POST.get("item_count", "1"))
        item_forms = [PurchaseItemForm(request.POST, prefix=str(i)) for i in range(item_count)]

        if order_form.is_valid() and all(f.is_valid() for f in item_forms):
            order = order_form.save()
            for f in item_forms:
                item = f.save(commit=False)
                item.purchase_order = order
                item.save()
            messages.success(request, "Purchase order created successfully!")
            return redirect("purchaseorder_list")
    else:
        order_form = PurchaseOrderForm()
        item_forms = [PurchaseItemForm(prefix="0")]

    context = {"order_form": order_form, "item_forms": item_forms}
    return render(request, "store/purchaseorder_form.html", context)


# ==========================
# WAREHOUSE VIEWS
# ==========================
class WarehouseListView(ListView):
    model = Warehouse
    template_name = "store/warehouse_list.html"
    context_object_name = "warehouses"


class WarehouseCreateView(CreateView):
    model = Warehouse
    form_class = WarehouseForm
    template_name = "store/warehouse_form.html"
    success_url = "/warehouses/"


# ==========================
# STOCK VIEWS
# ==========================
class StockListView(ListView):
    model = Stock
    template_name = "store/stock_list.html"
    context_object_name = "stocks"


class StockMovementListView(ListView):
    model = StockMovement
    template_name = "store/stockmovement_list.html"
    context_object_name = "movements"


class StockMovementCreateView(CreateView):
    model = StockMovement
    form_class = StockMovementForm
    template_name = "store/stockmovement_form.html"
    success_url = "/stock-movements/"

    def form_valid(self, form):
        movement = form.save(commit=False)
        movement.save()

        # Update stock automatically
        stock, created = Stock.objects.get_or_create(
            product=movement.product,
            warehouse=movement.warehouse,
            defaults={"quantity": 0}
        )
        if movement.movement_type == "in":
            stock.quantity += movement.quantity
        elif movement.movement_type == "out":
            stock.quantity -= movement.quantity
        stock.save()

        messages.success(self.request, "Stock movement recorded successfully!")
        return redirect("stockmovement_list")

