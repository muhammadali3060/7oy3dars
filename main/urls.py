from django.urls import path

from .views import (home, about, book_detail, book_by_category, add_book, update_book,
                    delete_book)

urlpatterns = [
    path('', home, name='home'),
    path('category/<int:category_id>/', book_by_category, name='book_by_category'),
    path('about/', about, name='about'),
    path('book/<int:book_id>/', book_detail, name='detail'),
    path('book/<int:pk>/update/', update_book, name='update_book'),
    path('book/<int:pk>/delete/', delete_book, name='delete_book'),

    path('book/add/', add_book, name='add_book'),
]