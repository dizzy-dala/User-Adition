from django.test import TestCase
from django.urls import reverse
from .models import User
from django.contrib.auth.models import User as AuthUser

# simple tests for basic functionality
class RegistrationTests(TestCase):
    def setUp(self):
        # create a login user
        self.auth_user = AuthUser.objects.create_user(username='admin', password='pass')
        self.client.login(username='admin', password='pass')
        # create sample user record
        self.record = User.objects.create(
            name='Alice',
            email='alice@example.com',
            password='secret',
            mobile_number='1234567890',
            date_of_birth='1990-01-01'
        )

    def test_list_view_requires_login(self):
        self.client.logout()
        resp = self.client.get(reverse('user_list'))
        self.assertEqual(resp.status_code, 302)  # redirect to login

    def test_list_and_pagination(self):
        resp = self.client.get(reverse('user_list'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Alice')

    def test_add_user(self):
        data = {
            'name': 'Bob',
            'email': 'bob@example.com',
            'password': 'bobpass',
            'mobile_number': '0987654321',
            'date_of_birth': '1985-12-12'
        }
        resp = self.client.post(reverse('add_user'), data)
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(User.objects.filter(name='Bob').exists())

    def test_edit_user(self):
        url = reverse('edit_user', args=(self.record.id,))
        # provide all required fields; password blank to keep existing
        resp = self.client.post(url, {
            'name': 'Alice2',
            'email': 'alice@example.com',
            'password': '',
            'mobile_number': self.record.mobile_number,
            'date_of_birth': self.record.date_of_birth,
        })
        self.assertEqual(resp.status_code, 302)
        self.record.refresh_from_db()
        self.assertEqual(self.record.name, 'Alice2')

    def test_delete_user(self):
        url = reverse('delete_user', args=(self.record.id,))
        resp = self.client.post(url)
        self.assertEqual(resp.status_code, 302)
        self.assertFalse(User.objects.filter(pk=self.record.id).exists())
