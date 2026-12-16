from django.contrib.auth import get_user_model
from django.test import TestCase


class PageViewTests(TestCase):
    def test_home_page(self):
        response = self.client.get('/')

        self.assertContains(response, 'Home')

    def test_about_page(self):
        response = self.client.get('/about/')

        self.assertContains(response, 'About')

    def test_contact_page(self):
        response = self.client.get('/contact/')

        self.assertContains(response, 'Contact')

    def test_missing_page_returns_not_found(self):
        response = self.client.get('/missing/')

        self.assertEqual(response.status_code, 404)

    def test_admin_login_page_is_available(self):
        response = self.client.get('/admin/login/')

        self.assertEqual(response.status_code, 200)

    def test_superuser_can_open_admin(self):
        user = get_user_model().objects.create_superuser(
            username='admin-test',
            email='admin-test@example.com',
            password='test-password',
        )
        self.client.force_login(user)

        response = self.client.get('/admin/')

        self.assertEqual(response.status_code, 200)
