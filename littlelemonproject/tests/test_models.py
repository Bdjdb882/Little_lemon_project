from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from restaurant.models import Menu
from restaurant.serializers import MenuSerializer

class MenuViewTest(TestCase):
    def setUp(self):
        Menu.objects.create(Title="Pizza", Price=10, Inventory=5)
        Menu.objects.create(Title="Burger", Price=12, Inventory=10)

    def test_getall(self):
        response = self.client.get(reverse('menu-items'))
        items = Menu.objects.all()
        serializer = MenuSerializer(items, many=True)
        self.assertEqual(response.data, serializer.data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)