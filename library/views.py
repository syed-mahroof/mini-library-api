from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Book, Borrow
from .serializers import RegisterSerializer, BookSerializer, BorrowSerializer
from django.utils import timezone

# Create your views here.


# Register View
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer


# Books CRUD
class BookListCreateView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def get_permissions(self):
        if self.request.method in ['POST', 'PUT', 'DELETE']:
            return [permissions.IsAdminUser()]
        return [permissions.IsAuthenticated()]


# Borrow a book
from rest_framework.views import APIView

class BorrowBookView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, book_id):
        book = get_object_or_404(Book, id=book_id)
        if Borrow.objects.filter(user=request.user, book=book, returned_at__isnull=True).exists():
            return Response({"message": "Already borrowed this book"}, status=400)
        if book.available_copies < 1:
            return Response({"message": "No copies available"}, status=400)
        Borrow.objects.create(user=request.user, book=book)
        book.available_copies -= 1
        book.save()
        return Response({"message": "Book borrowed successfully"})


class ReturnBookView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, book_id):
        borrow = Borrow.objects.filter(user=request.user, book__id=book_id, returned_at__isnull=True).first()
        if not borrow:
            return Response({"message": "You haven't borrowed this book"}, status=400)
        borrow.returned_at = timezone.now()
        borrow.save()
        borrow.book.available_copies += 1
        borrow.book.save()
        return Response({"message": "Book returned successfully"})


class MyBorrowsView(generics.ListAPIView):
    serializer_class = BorrowSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Borrow.objects.filter(user=self.request.user)