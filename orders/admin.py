from django.contrib import admin
from .models import Order, OrderItem, MenuItem, Category
# Register your models here.

admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(MenuItem)
admin.site.register(Category)
