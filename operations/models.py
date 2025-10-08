from django.db import models
from django.utils import timezone
from store.models import Product  # Assuming your Product model is in the 'store' app


# ===========================
# 🧍 SUPPLIER MODEL
# ===========================

class Supplier(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


# ===========================
# 🏭 STOCK MODEL
# ===========================

class Stock(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="stock_items")
    quantity = models.PositiveIntegerField(default=0)
    warehouse_id = models.IntegerField(default=1)  # Optional: If you plan to support multiple warehouses
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.product.name} - {self.quantity} in stock"


# ===========================
# 🧾 PURCHASE MODEL
# ===========================

class Purchase(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="purchases")
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, blank=True, related_name="purchases")
    quantity = models.PositiveIntegerField()
    cost_price = models.DecimalField(max_digits=10, decimal_places=2)
    purchase_date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Purchase of {self.product.name} ({self.quantity}) from {self.supplier or 'Unknown'}"


# ===========================
# 💰 SALE MODEL
# ===========================

class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="sales")
    quantity = models.PositiveIntegerField()
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    sale_date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Sale of {self.product.name} ({self.quantity})"


# ===========================
# OPTIONAL: STOCK HISTORY (if you want tracking)
# ===========================

class StockHistory(models.Model):
    ACTION_CHOICES = [
        ('PURCHASE', 'Purchase Added'),
        ('SALE', 'Sale Deducted'),
        ('ADJUSTMENT', 'Manual Adjustment'),
    ]

    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    quantity_changed = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
    remarks = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.product.name} - {self.action} ({self.quantity_changed})"
