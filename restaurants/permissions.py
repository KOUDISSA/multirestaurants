from rest_framework import permissions
from django.shortcuts import get_object_or_404
from .models import Restaurant, RestaurantUser
from django.contrib.auth.models import Group

#Owner Permission
class IsRestaurantOwner(permissions.BasePermission):
    def has_permission(self, request, view):
        restaurant_id = view.kwargs.get("id")
        if restaurant_id:
            restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    
        return request.user == restaurant.owner
    
#Manager Permission
class IsManager(permissions.BasePermission):
    def has_permission(self, request, view):
        restaurant_id = view.kwargs["id"]
        if restaurant_id:
            restaurant = get_object_or_404(Restaurant, id=restaurant_id)
            #check first if user belongs to the restaurant
            if RestaurantUser.objects.filter(user=request.user, restaurant=restaurant).exists():
                return request.user.groups.filter(name='Manager').exists() #check if user is a manager
        return False
    
#Delivery crew Permission
class IsDeliveryCrew(permissions.BasePermission):
    def has_permission(self, request, view):
        restaurant_id = view.kwargs["id"]
        if restaurant_id:
            restaurant = get_object_or_404(Restaurant, id=restaurant_id)
            #check first if user belongs to the restaurant
            if RestaurantUser.objects.filter(user=request.user, restaurant=restaurant).exists():
                return request.user.groups.filter(name='Delivery crew').exists() #chek if user is a delivery
        return False