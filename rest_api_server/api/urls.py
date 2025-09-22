

from django.urls import path
from .views.sales_views import SalesByCityView, SalesByCategoryView

urlpatterns = [
    path('sales/by-city/', SalesByCityView.as_view(), name='sales-by-city'),
    path('sales/by-category/', SalesByCategoryView.as_view(), name='sales-by-category'),
]


