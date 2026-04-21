from django.shortcuts import render
from .models import Brand, Car

def home(requests):
    brands = Brand.objects.all()
    cars = Car.objects.all()
    context = {
        'brands': brands,
        'cars': cars
    }
    return render(requests, 'main/index.html', context)

def cars_by_brand(requests, brand_id):
    brands = Brand.objects.all()
    cars = Car.objects.filter(brand_id= brand_id)
    context = {
        'brands': brands,
        'cars': cars
    }
    return render(requests, 'main/index.html', context)

def car_detail(requests, car_id):
    car = Car.objects.get(id = car_id)
    brands = Brand.objects.all()
    context = {
        'car': car,
        'brands': brands
    }
    return render(requests, 'main/detail.html', context)