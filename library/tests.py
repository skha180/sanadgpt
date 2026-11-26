from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import KnowledgeSource
class LibraryTests(TestCase):
 def setUp(self):
  self.user=User.objects.create_user(username='owner',password='StrongPass!12345')
  self.other=User.objects.create_user(username='other',password='StrongPass!12345')
 def test_user_can_add_source(self):
  self.client.login(username='owner',password='StrongPass!12345')
  r=self.client.post(reverse('source_add'),{'title':'Sample source','author':'Author','source_type':'book','language':'Arabic','rights_basis':'Public domain'})
  self.assertEqual(r.status_code,302); self.assertTrue(KnowledgeSource.objects.filter(owner=self.user,title='Sample source').exists())
 def test_cannot_view_another_users_source(self):
  item=KnowledgeSource.objects.create(owner=self.other,title='Private source')
  self.client.login(username='owner',password='StrongPass!12345')
  self.assertEqual(self.client.get(reverse('source_detail',args=[item.pk])).status_code,404)
