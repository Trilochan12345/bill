from django.contrib import admin
from .models import (
    Supplier, Product, PurchaseOrder, PurchaseItem,
    Warehouse, Stock, StockMovement
)
from operations.admin import StockInline 
# Register your models here.
class PurchaseItemInline(admin.TabularInline):
    model = PurchaseItem
    extra = 1


@admin.register(PurchaseOrder)
class PurchaseOrderAdmin(admin.ModelAdmin):
    list_display = ("id", "supplier", "order_date", "status")
    list_filter = ("status", "order_date")
    search_fields = ("supplier__name",)
    inlines = [PurchaseItemInline]


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone")
    search_fields = ("name", "email", "phone")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "cost_price", "selling_price","quantity")
    search_fields = ("name",)
    inlines = [StockInline]


# ============================
# STORE & INVENTORY
# ============================

@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ("name", "location")
    search_fields = ("name", "location")


@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ("product", "warehouse", "quantity")
    list_filter = ("warehouse",)
    search_fields = ("product__name", "warehouse__name")


# ============================
# OPERATIONS / MOVEMENTS
# ============================

@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ("product", "warehouse", "movement_type", "quantity", "date", "reference")
    list_filter = ("movement_type", "date", "warehouse")
    search_fields = ("product__name", "reference")