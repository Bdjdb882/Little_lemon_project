from django.urls import path
from . import views
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('book/', views.book, name='book'),
    path('menu/items', views.MenuItemsView.as_view(), name='menu-items'),
    path('menu/items/<int:pk>', views.SingleMenuItemView.as_view(), name='menu-item'),
    path('api-token-auth/', obtain_auth_token),
]