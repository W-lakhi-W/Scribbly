from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Blog


class BlogPermissionsTests(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="writer",
            password="test-password",
        )

    def test_blog_list_is_public(self):
        Blog.objects.create(title="Public blog", content="Content", owner=self.user)

        response = self.client.get("/api/blogs/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_anonymous_user_cannot_create_blog(self):
        response = self.client.post(
            "/api/blogs/",
            {"title": "A valid title", "content": "Content"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(Blog.objects.count(), 0)

    def test_authenticated_user_can_create_blog(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            "/api/blogs/",
            {"title": "A valid title", "content": "Content"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Blog.objects.get().owner, self.user)
