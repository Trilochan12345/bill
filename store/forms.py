from django import forms
from .models import Supplier, Product, PurchaseOrder, PurchaseItem, Warehouse, Stock, StockMovement,ProductCategory


# ==========================
# SUPPLIER FORM
# ==========================
class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = ["name", "email", "phone", "address"]


# ==========================
# PRODUCT FORM
# ==========================


class ProductCategoryForm(forms.ModelForm):
    class Meta:
        model = ProductCategory
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input'}),
            'description': forms.Textarea(attrs={'class': 'form-input'}),
        }

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'cost_price', 'selling_price', 'quantity', 'supplier', 'category', 'image']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'border border-gray-300 rounded p-2 w-full focus:ring-2 focus:ring-indigo-400'}),
            'description': forms.Textarea(attrs={'class': 'border border-gray-300 rounded p-2 w-full focus:ring-2 focus:ring-indigo-400', 'rows': 4}),
            'cost_price': forms.NumberInput(attrs={'class': 'border border-gray-300 rounded p-2 w-full focus:ring-2 focus:ring-indigo-400'}),
            'selling_price': forms.NumberInput(attrs={'class': 'border border-gray-300 rounded p-2 w-full focus:ring-2 focus:ring-indigo-400'}),
            'quantity': forms.NumberInput(attrs={'class': 'border border-gray-300 rounded p-2 w-full focus:ring-2 focus:ring-indigo-400'}),
            'supplier': forms.Select(attrs={'class': 'border border-gray-300 rounded p-2 w-full focus:ring-2 focus:ring-indigo-400'}),
            'category': forms.Select(attrs={'class': 'border border-gray-300 rounded p-2 w-full focus:ring-2 focus:ring-indigo-400'}),
        }
# ==========================
# PURCHASE ORDER FORM
# ==========================
class PurchaseOrderForm(forms.ModelForm):
    class Meta:
        model = PurchaseOrder
        # order_date is auto_now_add → DO NOT include
        fields = ["supplier", "status"]


# ==========================
# PURCHASE ITEM FORM
# ==========================
class PurchaseItemForm(forms.ModelForm):
    class Meta:
        model = PurchaseItem
        fields = ["product", "quantity", "cost_price"]


# ==========================
# WAREHOUSE FORM
# ==========================
class WarehouseForm(forms.ModelForm):
    class Meta:
        model = Warehouse
        fields = ["name", "location"]


# ==========================
# STOCK FORM
# ==========================
class StockForm(forms.ModelForm):
    class Meta:
        model = Stock
        fields = ["product", "warehouse", "quantity"]


# ==========================
# STOCK MOVEMENT FORM
# ==========================
class StockMovementForm(forms.ModelForm):
    class Meta:
        model = StockMovement
        fields = ["product", "warehouse", "movement_type", "quantity", "reference"]
