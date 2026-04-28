from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator  # المكتبه دي كلها حاجات لل validation

# Create your models here.

class Order(models.Model):
    choice = [
        ('Pending','Pending'),
        ('Preparing','Preparing'),
        ('Ready','Ready'),
        ('Delivered','Delivered'),
    ]
    customer_name = models.CharField(max_length=50)
    status = models.CharField(max_length=50, choices=choice)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer_name} - {self.status}"

class OrderItem(models.Model):
    quantity = models.IntegerField(default=1, validators=[MinValueValidator(1),MaxValueValidator(15)]) # حاجات built in بتحط شروط معيه
    # subtotal = (price * quantity)
    order = models.ForeignKey(Order,on_delete=models.CASCADE)
    menu_item = models.ForeignKey('MenuItem',on_delete=models.CASCADE)
    
    def subtotal(self):
        return (self.quantity * self.menu_item.price)
    
    def __str__(self):
        return f"{self.order.customer_name} => {self.quantity} {self.menu_item}"


class Category(models.Model):
    name = models.CharField(max_length=60,unique=True)

    def __str__(self):
        return self.name

class MenuItem(models.Model):
    price = models.DecimalField(max_digits=4, decimal_places=0)
    available = models.BooleanField()
    name = models.CharField(max_length=100)
    description = models.TextField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.name



