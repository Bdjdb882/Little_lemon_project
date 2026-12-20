from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('book/', views.book, name='book'),
    path('menu/items', views.MenuItemsView.as_view()),
    path('menu/items/<int:pk>', views.SingleMenuItemView.as_view()),
]