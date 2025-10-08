from django import forms
from .models import Purchase, Product, Supplier, Stock, Sale


# ===========================
# 📦 STOCK FORM
# ===========================

class StockForm(forms.ModelForm):
    class Meta:
        model = Stock
        fields = ['product', 'quantity']
        widgets = {
            'product': forms.Select(attrs={
                'class': 'border border-gray-300 rounded p-2 w-full focus:ring focus:ring-blue-200'
            }),
            'quantity': forms.NumberInput(attrs={
                'class': 'border border-gray-300 rounded p-2 w-full focus:ring focus:ring-blue-200'
            }),
        }


# ===========================
# 🧾 PURCHASE FORM
# ===========================

class PurchaseForm(forms.ModelForm):
    class Meta:
        model = Purchase
        fields = ['product', 'supplier', 'quantity', 'cost_price']
        widgets = {
            'product': forms.Select(attrs={
                'class': 'border border-gray-300 rounded p-2 w-full focus:ring focus:ring-green-200'
            }),
            'supplier': forms.Select(attrs={
                'class': 'border border-gray-300 rounded p-2 w-full focus:ring focus:ring-green-200'
            }),
            'quantity': forms.NumberInput(attrs={
                'class': 'border border-gray-300 rounded p-2 w-full focus:ring focus:ring-green-200'
            }),
            'cost_price': forms.NumberInput(attrs={
                'class': 'border border-gray-300 rounded p-2 w-full focus:ring focus:ring-green-200'
            }),
        }


# ===========================
# 💰 SALE FORM
# ===========================



class StockUpdateForm(forms.ModelForm):
    class Meta:
        model = Stock
        fields = ['quantity']
        widgets = {
            'quantity': forms.NumberInput(attrs={'class': 'border border-gray-300 rounded p-2 w-20'}),
        }

class SaleForm(forms.ModelForm):
    # Optional field to display current stock (read-only)
    current_stock = forms.IntegerField(label="Current Stock", required=False, disabled=True)

    class Meta:
        model = Sale
        fields = ['product', 'quantity', 'selling_price']

        widgets = {
            'product': forms.Select(attrs={'class': 'border border-gray-300 rounded p-2 w-full'}),
            'quantity': forms.NumberInput(attrs={'class': 'border border-gray-300 rounded p-2 w-full'}),
            'selling_price': forms.NumberInput(attrs={'class': 'border border-gray-300 rounded p-2 w-full'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # If a product is selected, populate current stock
        if 'product' in self.data:
            try:
                product_id = int(self.data.get('product'))
                stock = Stock.objects.filter(product_id=product_id).first()
                self.fields['current_stock'].initial = stock.quantity if stock else 0
            except (ValueError, Product.DoesNotExist):
                self.fields['current_stock'].initial = 0
        else:
            self.fields['current_stock'].initial = 0
