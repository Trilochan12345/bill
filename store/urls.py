from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    # Suppliers
    path("suppliers/", views.SupplierListView.as_view(), name="supplier_list"),
    path("suppliers/add/", views.SupplierCreateView.as_view(), name="supplier_add"),
    path("suppliers/<int:pk>/edit/", views.SupplierUpdateView.as_view(), name="supplier_edit"),
    path("suppliers/<int:pk>/delete/", views.SupplierDeleteView.as_view(), name="supplier_delete"),


    path('categories/', views.ProductCategoryListView.as_view(), name='category_list'),
    path('categories/add/', views.ProductCategoryCreateView.as_view(), name='category_add'),
    path('category/<int:id>/edit/', views.category_edit, name='category_edit'),
    path('category/<int:id>/delete/', views.category_delete, name='category_delete'),
    # Products
    path("products/", views.ProductListView.as_view(), name="product_list"),
    path('products/add/', views.ProductCreateView.as_view(), name='product_add'),
    path('stockproducts/add/', views.stockProductCreateView.as_view(), name='stockproduct_add'),
    path('sellproducts/add/', views.sellProductCreateView.as_view(), name='sellproduct_add'),
    path("products/<int:pk>/edit/", views.ProductUpdateView.as_view(), name="product_edit"),
    path("products/<int:pk>/delete/", views.ProductDeleteView.as_view(), name="product_delete"),
    path('products/<int:pk>/', views.ProductDetailView.as_view(), name='product_detail'),

    # Purchase Orders
    path("purchase-orders/", views.PurchaseOrderListView.as_view(), name="purchaseorder_list"),
    path("purchase-orders/add/", views.create_purchase_order, name="purchaseorder_add"),

    # Warehouse & Stock
    path("warehouses/", views.WarehouseListView.as_view(), name="warehouse_list"),
    path("warehouses/add/", views.WarehouseCreateView.as_view(), name="warehouse_add"),
    path("stocks/", views.StockListView.as_view(), name="stock_list"),

    # Stock Movements
    path("stock-movements/", views.StockMovementListView.as_view(), name="stockmovement_list"),
    path("stock-movements/add/", views.StockMovementCreateView.as_view(), name="stockmovement_add"),
    
]
