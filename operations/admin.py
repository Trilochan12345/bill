# operations/admin.py
from django.contrib import admin
from .models import Stock

class StockInline(admin.TabularInline):
    model = Stock
    extra = 0
    min_num = 1
    max_num = 1
