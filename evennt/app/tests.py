from django.test import TestCase

# Create your tests here.
from django.test import TestCase

class RegistrationTest(TestCase):
    def test_home_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)