from django.urls import path
from .views import car_detail, home, cars_by_brand

urlpatterns = [
    path('', home, name='home'),
    path('brand/<int:brand_id>/', cars_by_brand, name='cars_by_brand'),
    path('car/<int:car_id>/', car_detail, name='car_detail'),
]