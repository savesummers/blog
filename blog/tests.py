from django.test import TestCase
from django.contrib.auth import get_user_model 
from django.urls import reverse
from .models import Post

# Create your tests here.

class BlogTests(TestCase):

    @classmethod
    def setUpTestData(cls):

        cls.user = get_user_model().objects.create_user(
            username = 'TestCase',
            email = 'm.samapundo@gmail.com',
            password = 'secret'
        )

        cls.post = Post.objects.create(
            title = 'New Car',
            body = 'The new Audi 2026',
            author = cls.user,
        )

    def test_post_model(self):

        self.assertEqual(self.post.title, 'New Car')
        self.assertEqual(self.post.body, 'The new Audi 2026')
        self.assertEqual(self.post.author.username, 'TestCase')
        self.assertEqual(str(self.post), 'New Car')
        self.assertEqual(self.post.get_absolute_url(), '/post/1/')

    def test_if_url_exist_list(self):

        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_if_url_exist_detail(self):

        response = self.client.get('/post/1/')
        self.assertEqual(response.status_code, 200)

    def test_post_listview(self):

        response = self.client.get('home')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'The new Audi 2026')
        self.assertTemplateUsed(response, 'home.html')

    def test_post_detailview(self):

        response = self.client.get(reverse('post_detail', kwargs = {'pk':self.post.pk}))
        no_response = self.client.get(reverse('/post/100000/'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(no_response.status_code, 404)
        self.assertContains(response, 'New Car')
        self.assertTemplateUsed(response, 'post_detail.html')