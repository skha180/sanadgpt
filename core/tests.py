from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
class PublicPagesTests(TestCase):
 def test_home_loads(self): self.assertEqual(self.client.get(reverse('home')).status_code,200)
 def test_register_creates_account(self):
  r=self.client.post(reverse('register'),{'username':'researcher1','first_name':'Test','last_name':'User','email':'test@example.com','password1':'StrongPass!12345','password2':'StrongPass!12345'})
  self.assertEqual(r.status_code,302); self.assertTrue(User.objects.filter(username='researcher1').exists())
