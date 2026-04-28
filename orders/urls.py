from django.urls import path
from . import views, api


app_name = "orders"

urlpatterns = [
    path('menu',views.menu, name="menu"),
    path('',views.index, name="index"),
    path('buy/<int:item_id>',views.buy, name="buy"),
    path('done',views.done, name="done"),
    path('history', views.order_history, name="history"),

    path('api/', api.MenuItemAPI)
]