from django.shortcuts import redirect, render
from django.urls import reverse
from .models import MenuItem, Category, Order, OrderItem
from django.contrib.auth.decorators import login_required
# Create your views here.


@login_required
def index(request):
    food_item = MenuItem.objects.all()
    category = Category.objects.all()
    context = {"food_item": food_item, "category": category}
    return render(request, 'orders/index.html', context)

def buy(request, item_id):
    food_item = MenuItem.objects.all()

    if request.method == "POST":
        print("============================================")
        quantity = request.POST.get("quantity")
        print(quantity)
        order = Order.objects.create(customer_name=request.user.username,status = "Pending")
        print("before")
        item = MenuItem.objects.get(id=item_id)
        print("after")
        order_item = OrderItem.objects.create(quantity=quantity, order=order, menu_item=item)
        my_order_id = order_item.id
        print("done")
        return redirect(f"{reverse('orders:done')}?order_item={my_order_id}")
    
    context = {"food_item": food_item, "item_id": item_id}
    return render(request, 'orders/buy.html',context)


def menu(request):
    return render(request, 'orders/menu.html')


def done(request):
    order_item = request.GET.get('order_item')
    obj = OrderItem.objects.get(id= order_item)
    total = obj.subtotal()

    context = {"total":total}

    return render(request, "orders/done.html",context)



def order_history(request):

    orders = OrderItem.objects.filter(order__customer_name=request.user.username)
    context = {"orders":orders}
    return render(request, 'orders/order_history.html',context)

