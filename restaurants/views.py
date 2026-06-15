from django.shortcuts import render, get_object_or_404
from rest_framework import generics
from .models import *
from .serializers import *
from .permissions import IsRestaurantOwner, IsManager, IsDeliveryCrew
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.decorators import api_view, permission_classes
from django.contrib.auth.models import User, Group
from rest_framework.response import Response
from rest_framework import status
from decimal import Decimal

#Neighborhood  view
class NeighborhoodView(generics.ListCreateAPIView):
    queryset = Neighborhood.objects.all()
    serializer_class = NeighborhoodSerializer
    
    def get_queryset(self):
        district = District.objects.get(name='Makélékélé')
        return Neighborhood.objects.filter(district=district)
    
#Restaurants view
class RestaurantView(generics.ListCreateAPIView):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
    
    def get_permissions(self):  #performing permission
        if self.request.method == 'GET':
            return [IsAuthenticated()]
        return [IsAdminUser()]

    
class SingleRestaurantView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
    
    def get_permissions(self):  #performing permission
        if self.request.method == 'GET':
            return [IsAuthenticated()]
        return [IsAdminUser()]
    
# Menu items view
# Global 
class GlobalMenuItemView(generics.ListCreateAPIView):
    queryset = GlobalMenuItem.objects.all()
    serializer_class = GlobalMenuItemSerializer
    
# Single 
class SingleGlobalMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    queryset = GlobalMenuItem.objects.all()
    serializer_class = GlobalMenuItemSerializer
    
#Glabal for Restaurants
class RestaurantMenuItemView(generics.ListCreateAPIView):
    queryset = RestaurantMenuItem.objects.all()
    serializer_class = RestaurantMenuItemSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """retrieve only restaurant items"""
        
        restaurant_id = self.kwargs["id"]
        restaurant = get_object_or_404(Restaurant, id=restaurant_id)
        return RestaurantMenuItem.objects.filter(restaurant=restaurant)
    
    # def get_permissions(self):
    #     """method to perform permission so that only manager can make a post request"""
    #     if self.request.method == 'GET':
    #         return [IsAuthenticated()] # all users with GET request
    #     return [IsManager()]  # only manager for  the POST request
    
#Single for Restaurants
class SingleRestaurantMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    queryset = RestaurantMenuItem.objects.all()
    serializer_class = RestaurantMenuItemSerializer

    def get_queryset(self):
        """retrieve only restaurant items"""
        
        restaurant_id = self.kwargs["id"]
        restaurant = get_object_or_404(Restaurant, id=restaurant_id)
        # Partie à réviser encore afin de mieux comprendre
        item_id = self.kwargs["pk"]
        return RestaurantMenuItem.objects.filter(id=item_id, restaurant=restaurant)
    
    def get_permissions(self):
        """method to perform permission so that only manager can make a post request"""
        if self.request.method == 'GET':
            return [IsAuthenticated()] # all users with GET request
        return [IsManager()]  # only manager can DELETE, UPDATE items
    
#special for the restaurant owner 
# for added or deleted a restaurant user to the exist group
#manager group
@api_view(['GET','POST','DELETE'])
@permission_classes([IsRestaurantOwner])
def manager(request, id):
    username = request.data.get("username") #what this view accept
    if username:    # check if username is present
        user = get_object_or_404(User, username=username)
        
        #retrieve restaurant 
        restaurant = get_object_or_404(Restaurant, id=id)
        if RestaurantUser.objects.filter(user=user, restaurant=restaurant).exists():
            managers = Group.objects.get(name="Manager")
        else:
            return Response({'message': str(username) + " don't belong to that restaurant"})
            
        if request.method == 'POST':
            if user.groups.filter(name='Manager').exists(): # check first if the user already 
                                                            #in the manager group
                return Response({'message': str(username) + ' already exists'})
            managers.user_set.add(user) 
            return Response({'message': str(username) + ' added to the manager group'})
        
        elif request.method == 'DELETE':
            managers.user_set.remove(user)
            return Response({'message': str(username) + ' removed to the manager group'})
        
        elif request.method == 'GET':
            users_managers = managers.user_set.all() # retrieve all manager users
            #retrive only those who belong to the restaurant selected
            restaurant_users = RestaurantUser.objects.filter(user__in=users_managers, restaurant=restaurant)
            serialized_users = RestaurantUserSerializer(restaurant_users, many=True)
            return Response(serialized_users.data)
    
    return Response({'message': 'error'}, status.HTTP_400_BAD_REQUEST)

#Delivery group
@api_view(['GET','POST','DELETE'])
@permission_classes([IsRestaurantOwner])
def delivery_crew(request, id):
    username = request.data.get("username") #what this view accept
    if username:    # check if username is present
        user = get_object_or_404(User, username=username)
        
        #retrieve restaurant 
        restaurant = get_object_or_404(Restaurant, id=id)
        if RestaurantUser.objects.filter(user=user, restaurant=restaurant).exists():
            managers = Group.objects.get(name="Delivery crew")
        else:
            return Response({'message': str(username) + " don't belong to that restaurant"})
            
        if request.method == 'POST':
            if user.groups.filter(name='Delivery crew').exists(): # check first if the user already 
                                                            # exists in the delivery group
                return Response({'message': str(username) + ' already exists'})
            managers.user_set.add(user) 
            return Response({'message': str(username) + ' added to the delivery crew group'})
        
        elif request.method == 'DELETE':
            managers.user_set.remove(user)
            return Response({'message': str(username) + ' removed to the delivery crew group'})
        
        elif request.method == 'GET':
            users_managers = managers.user_set.all() # retrieve all manager users
            #retrive only those who belong to the restaurant selected
            restaurant_users = RestaurantUser.objects.filter(user__in=users_managers, restaurant=restaurant)
            serialized_users = RestaurantUserSerializer(restaurant_users, many=True)
            return Response(serialized_users.data)
    
    return Response({'message': 'error'}, status.HTTP_400_BAD_REQUEST)

#Cart View
class RestaurantCartView(generics.ListCreateAPIView):
    queryset = RestaurantCart.objects.all()
    serializer_class = RestaurantCartSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        restaurant_id = self.kwargs["id"]
        restaurant = get_object_or_404(Restaurant, id=restaurant_id) 
        #restaurant_items = RestaurantMenuItem.objects.filter(restaurant=restaurant)
        return RestaurantCart.objects.filter(restaurant=restaurant, user=self.request.user)
    
    # def get_restaurant(self):         #retrieve the restaurant
    #     restaurant_id = self.kwargs["id"]
    #     restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    #     return restaurant
    
    # def get_serializer_context(self): #create a context as a tool which transmit the object
    #     context = super().get_serializer_context()  #restaurant to the serializer
    #     context["restaurant"] = self.get_restaurant()
    #     return context
    
    
#Order view
class RestaurantOrderView(generics.ListCreateAPIView):
    serializer_class = RestaurantOrderSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        restaurant_id = self.kwargs.get("id")
        #retrieve restaurant
        restaurant = get_object_or_404(Restaurant, id=restaurant_id)
        if user and user.groups.filter(name='Manager').exists():
            return RestaurantOrder.objects.filter(restaurant=restaurant)
        elif user and user.groups.filter(name='Delivery crew').exists():
            return RestaurantOrder.objects.filter(restaurant=restaurant, delivery_crew__isnull=False)
        
        return RestaurantOrder.objects.filter(restaurant=restaurant, user=user)
    
    # def get_restaurant(self):
    #     """method to retrieve restaurant object"""
    #     restaurant_id = self.kwargs.get("id")
    #     restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    #     return restaurant
    
    # def get_serializer_context(self):
    #     """method to put restaurant in a contex dictionary"""
    #     context = super().get_serializer_context()
    #     context['restaurant'] = self.get_restaurant()
    #     return context
    
    def post(self, request, *args, **kwargs):
        """method to create oder instance"""
        #check firstly if user's cart exists in a specific restaurant
        restaurant_id = self.kwargs["id"]
        restaurant = get_object_or_404(Restaurant, id=restaurant_id)
        
        cart_items = RestaurantCart.objects.filter(restaurant=restaurant, user=self.request.user)
        if cart_items:
            #creating order element
            serialized_order = RestaurantOrderSerializer(data=request.data)
            serialized_order.is_valid(raise_exception=True)
            
            #complete order field
            total = sum(item.title.price * item.quantity for item in cart_items)
            order = RestaurantOrder.objects.create(
                restaurant = restaurant,
                user = request.user,
                delivery_crew = serialized_order.validated_data.get('delivery_crew'),
                status = serialized_order.validated_data.get('status', False),
                total = total,
                date = serialized_order.validated_data.get('date')
            )
            #adding cart items in order items
            for item in cart_items:
                item = RestaurantOrderItem.objects.create(
                    restaurant = restaurant,
                    order = order,
                    menuitem = item.title,
                    quantity = item.quantity,
                    unit_price = item.title.price,
                    price = item.title.price * item.quantity
                )
            #delete cart items
            cart_items.delete()
            return Response(RestaurantOrderSerializer(order).data, status.HTTP_201_CREATED)
        
        return Response({"message": "Empty Cart"})