from django.urls import path
from .views import StockListView, StockCreateView,PurchaseListView, PurchaseCreateView, StoreProductListView,SaleListView,ProductUpdateView
from . import views
urlpatterns = [
    path('stock/', StoreProductListView.as_view(), name='stock_list'),
    path('stock/add/', StockCreateView.as_view(), name='stock_add'),
    path('purchase/', PurchaseListView.as_view(), name='purchase_list'),
    path('purchase/add/', PurchaseCreateView.as_view(), name='purchase_add'),
    path('salelist/', SaleListView.as_view(), name='salelist'),
    #path('salelist/add/', SaleCreateView.as_view(), name='salelist_add'),
    path('product/<int:pk>/update-quantity/', views.update_product_quantity, name='update_product_quantity'), 
    path('product/update/<int:pk>/', ProductUpdateView.as_view(), name='product_update'),
]

