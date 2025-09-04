from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from django.core.serializers.json import DjangoJSONEncoder

# Create your views here.

def company_info(request):
    info = {
        'name': "Corproration Inc.",
        'founded': 2007,
        'employees': ['Alice', 'Bob', 'Charlie']
    }
    return JsonResponse(info)

def project_list(request):
    list = ['Project Alpha', 'Project Beta', 'Project Gamma']
    return JsonResponse(list, safe=False)

class Car:
    def __init__(self, model, year, price):
        self.model = model
        self.year = year
        self.price = price
    
class CarEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, Car):
            return {"model": obj.model, "year": obj.year, "price": obj.price}
        return super().default(obj)
    
def car_info(request):
    car = Car("Tesla Model S", 2023, 90000)
    return JsonResponse(car, safe=False, encoder=CarEncoder)