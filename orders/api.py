from .serializers import MenuItemSerializer
from . models import MenuItem
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination



@api_view(['GET'])
def MenuItemAPI(request):
    items = MenuItem.objects.all()
    paginator = PageNumberPagination()
    paginator.page_size = 2
    queryset = paginator.paginate_queryset(items, request)
    data = MenuItemSerializer(queryset, many=True).data
    response = Response({'data':data})
    return response