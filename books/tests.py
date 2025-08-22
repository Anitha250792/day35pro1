from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Book
from datetime import date

class BookAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="pass123")
        self.admin = User.objects.create_superuser(username="admin", password="admin123")
        self.book = Book.objects.create(title="Django", author="Ani", published_date=date.today())

    def test_get_books_unauthenticated(self):
        response = self.client.get("/api/books/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_books_authenticated(self):
        self.client.login(username="testuser", password="pass123")
        response = self.client.get("/api/books/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_book(self):
        self.client.login(username="testuser", password="pass123")
        response = self.client.post("/api/books/", {"title": "New Book", "author": "Me", "published_date": "2025-01-01"})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_update_book(self):
        self.client.login(username="testuser", password="pass123")
        response = self.client.put(f"/api/books/{self.book.id}/", {"title": "Updated", "author": "Me", "published_date": "2025-01-01"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_book_non_admin(self):
        self.client.login(username="testuser", password="pass123")
        response = self.client.delete(f"/api/books/{self.book.id}/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_delete_book_admin(self):
        self.client.login(username="admin", password="admin123")
        response = self.client.delete(f"/api/books/{self.book.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
