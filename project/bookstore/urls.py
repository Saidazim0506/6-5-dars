from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='book_list'),
    path('genre/<int:genre_id>/', views.index, name='book_by_genre'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
]
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='book_list'),
    path('genre/<int:genre_id>/', views.index, name='book_by_genre'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
]
