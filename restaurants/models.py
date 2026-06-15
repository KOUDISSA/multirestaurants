from django.db import models
from django.contrib.auth.models import User

#City model
class City(models.Model):
    name = models.CharField(max_length=255, db_index=True)
    def __str__(self):
        return self.name
    
#District model
class District(models.Model):
    name = models.CharField(max_length=255, db_index=True)
    city = models.ForeignKey(City, on_delete=models.CASCADE, default=4)
    def __str__(self):
        return self.name
    
    class Meta:
        unique_together = ('name', 'city')
    
#Neighborhood model
class Neighborhood(models.Model):
    name = models.CharField(max_length=255, db_index=True)
    district = models.ForeignKey(District, on_delete=models.CASCADE)
    def __str__(self):
        return self.name
    
#Street model
class Street(models.Model):
    name = models.CharField(max_length=255, db_index=True)
    neighborhood = models.ForeignKey(Neighborhood, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name
    
#Address model
class Address(models.Model):
    number = models.CharField(max_length=100, null=True, blank=True)
    street = models.ForeignKey(Street, on_delete=models.CASCADE, related_name='addresses')
    
    def __str__(self):
        string = '{} {}, {}, {}'.format(self.number, self.street, self.street.neighborhood, self.street.neighborhood.district)
        return string

#Restaurant information
class Restaurant(models.Model):
    name = models.CharField(max_length=255, db_index=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='restaurants_owner')
    address = models.ForeignKey(Address, on_delete=models.SET_NULL, null=True, db_index=True)
    telephone= models.CharField(max_length=9,null=True, blank=True)
    
    class Meta:
        unique_together = ('name', 'owner')
        
    def __str__(self):
        return self.name
        
# Categories and Menu items
# Categories
class GlobalCategory(models.Model):
    slug = models.SlugField()
    title = models.CharField(max_length=255, db_index=True)
    
    def __str__(self):
        return self.title

# Menu items
class GlobalMenuItem(models.Model):
    title = models.CharField(max_length=255, db_index=True)
    category = models.ForeignKey(GlobalCategory, on_delete=models.PROTECT)
    
    def __str__(self):
        return self.title
    
#Restaurant Categories
class RestaurantCategory(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='restaurants_category')
    category = models.ForeignKey(GlobalCategory, on_delete=models.CASCADE)
    custom_name = models.CharField(max_length=255)
    
#Restaurants Menu items
class RestaurantMenuItem(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='restaurants_menuitems')
    title = models.ForeignKey(GlobalMenuItem, on_delete=models.CASCADE, related_name='restaurants_items', null=True, blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, db_index=True)
    featured = models.BooleanField(db_index=True)
    
    def __str__(self):
        return str(self.title)
        
#Restaurants Users
class RestaurantUser(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='restaurants_users')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='users')
    
    def __str__(self):
        return self.user.username
    
#Carts
class RestaurantCart(models.Model):
    """Class for creating cart instances for users"""
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='restaurants_carts')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.ForeignKey(RestaurantMenuItem, on_delete=models.CASCADE)
    quantity = models.SmallIntegerField()
    
    def __str__(self):
        return self.title.title
    
    class Meta:
        """class to make fields combination unique for cart model"""
        unique_together = ( 'title', 'user', 'restaurant')
        
#order
class RestaurantOrder(models.Model):
    """Class for creating order instances for users"""
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='restaurants_orders')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    delivery_crew = models.ForeignKey(RestaurantUser, on_delete=models.SET_NULL, related_name='delivery_crew', null=True)
    status = models.BooleanField(db_index=True, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(db_index=True)

#Order Items
class RestaurantOrderItem(models.Model):
    """Class for creating instances of order items of users"""
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='restaurants_orderItems')
    order = models.ForeignKey(RestaurantOrder, on_delete=models.CASCADE)
    menuitem = models.ForeignKey(RestaurantMenuItem, on_delete=models.CASCADE)
    quantity =models.SmallIntegerField()
    unit_price = models.DecimalField(max_digits=6, decimal_places=2)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        """class to make fields combination unique for orderItem model"""
        unique_together = ( 'order','menuitem', 'restaurant')