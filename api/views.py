from rest_framework import viewsets
from .models import MenuItem, Table, Inventory, Order, Reservation
from .serializers import (
    MenuItemSerializer,
    TableSerializer,
    InventorySerializer,
    OrderSerializer,
    ReservationSerializer
)


class MenuItemViewSet(viewsets.ModelViewSet):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer


class TableViewSet(viewsets.ModelViewSet):
    queryset = Table.objects.all()
    serializer_class = TableSerializer


class InventoryViewSet(viewsets.ModelViewSet):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    def perform_create(self, serializer):
        order = serializer.save()

        for item in order.items.all():
            try:
                inventory = Inventory.objects.get(item_name=item.name)
                if inventory.quantity > 0:
                    inventory.quantity -= 1
                    inventory.save()
            except Inventory.DoesNotExist:
                pass


class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer

    def perform_create(self, serializer):
        table = serializer.validated_data['table']

        if not table.is_available:
            raise Exception("Table is already reserved")

        table.is_available = False
        table.save()

        serializer.save()