from django.urls import path
from .views import RegisterView, BookListCreateView, BorrowBookView, ReturnBookView, MyBorrowsView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('books/', BookListCreateView.as_view(), name='books'),
    path('borrow/<int:book_id>/', BorrowBookView.as_view(), name='borrow'),
    path('return/<int:book_id>/', ReturnBookView.as_view(), name='return'),
    path('my-borrows/', MyBorrowsView.as_view(), name='my-borrows'),
]
