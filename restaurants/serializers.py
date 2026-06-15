from rest_framework import serializers
from .models import *
from rest_framework.validators import UniqueValidator, UniqueTogetherValidator
from django.contrib.auth.models import Group
from django.shortcuts import get_object_or_404

#District serializer
class DistrictSerialzer(serializers.ModelSerializer):
    class Meta:
        model = District
        fields = '__all__'

#Neighborhood Serializer
class NeighborhoodSerializer(serializers.ModelSerializer):
    district = DistrictSerialzer()
    class Meta:
        model = Neighborhood
        fields = '__all__'
        
# Restaurant Serializer
class RestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = '__all__'
        validators = [UniqueTogetherValidator(
            queryset=Restaurant.objects.all(),
            fields=['name', 'owner', 'address', 'telephone']
        )]
        
# Glabal Menu Item Serializer
class GlobalMenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = GlobalMenuItem
        fields = '__all__'
        extra_kwargs = {
            'title': {'validators': [UniqueValidator(queryset=GlobalMenuItem.objects.all())]}
        }
        
# Glabal Menu Item Serializer
class RestaurantMenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = RestaurantMenuItem
        fields = '__all__'
        extra_kwargs = {
            'title': {'validators': [UniqueValidator(queryset=RestaurantMenuItem.objects.all())]},
            'price': {'min_value': 250},
        }
        
#Restaurant users Serializer
class RestaurantUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = RestaurantUser
        fields = '__all__'
        
#Cart serializer
class RestaurantCartSerializer(serializers.ModelSerializer):
    price = serializers.SerializerMethodField(method_name='unit_price') # field added
    total = serializers.SerializerMethodField(method_name='total_price') # field added
    class Meta:
        model = RestaurantCart
        fields = ['restaurant','user', 'title', 'quantity', 'price', 'total']
        
    def unit_price(self, product:RestaurantCart):
        """method to add unit price field"""
        return product.title.price
    
    def total_price(self, product:RestaurantCart):
        """method to add total field"""
        total = product.title.price * product.quantity
        return total
    
    # def __init__(self, *args, **kwargs): # permit to filter data in fields 
    #     super().__init__(self, *args, **kwargs)
        
    #     restaurant = self.context["restaurant"]

    #     self.fields["title"].queryset = RestaurantMenuItem.objects.filter(restaurant=restaurant)
    #     self.fields["user"].queryset = RestaurantUser.objects.filter(restaurant=restaurant)
    #     self.fields["restaurant"].queryset = Restaurant.objects.filter(
    #         id=restaurant.id
    #     )
            

#order item     
class RestaurantOrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = RestaurantOrderItem
        fields = '__all__'

#order       
class RestaurantOrderSerializer(serializers.ModelSerializer):
    items = RestaurantOrderItemSerializer(read_only=True, many=True, source='restaurantorderitem_set')
    class Meta:
        model = RestaurantOrder
        fields = ['id', 'user', 'delivery_crew', 'status', 'date', 'items']
        read_only_fields = ['user']
        
    # def __init__(self, *args, **kwargs):
    #     """"method for puting condition in fields"""
    #     super().__init__(self, *args, **kwargs)
    #     restaurant = self.context['restaurant']
    #     #condition in fields
    #     # delivery_crew_group = Group.objects.get(name='Manager')
    #     # delivery_crew_users = delivery_crew_group.delivery_crew.all()
    #     self.fields['user'].queryset = RestaurantUser.objects.filter(restaurant=restaurant)