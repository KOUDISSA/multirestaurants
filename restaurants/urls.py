from django.urls import path
from .import views

urlpatterns = [
    path('neighborhood', views.NeighborhoodView.as_view()),
    path('restaurants', views.RestaurantView.as_view()),
    #restaurants information
    path('restaurants/<int:pk>', views.SingleRestaurantView.as_view()),
    #menu items
    path('global-items', views.GlobalMenuItemView.as_view()),
    path('global-items/<int:pk>', views.SingleGlobalMenuItemView.as_view()),
    path('restaurants/<int:id>/menu-items', views.RestaurantMenuItemView.as_view()),
    path('restaurants/<int:id>/menu-items/<int:pk>', views.SingleRestaurantMenuItemView.as_view()),
    #groups urls
    path('restaurants/<int:id>/groups/manager/users', views.manager),
    path('restaurants/<int:id>/groups/delivery-crew/users', views.delivery_crew),
    #carts
    path('restaurants/<int:id>/cart/menu-items', views.RestaurantCartView.as_view()),
    #order
    path('restaurants/<int:id>/orders', views.RestaurantOrderView.as_view()),
]