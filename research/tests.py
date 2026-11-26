from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import ResearchQuestion
class ResearchTests(TestCase):
 def setUp(self): self.user=User.objects.create_user(username='reader',password='StrongPass!12345')
 def test_question_is_saved_without_fake_answer(self):
  self.client.login(username='reader',password='StrongPass!12345')
  r=self.client.post(reverse('research_ask'),{'question':'How should I research this topic?','language':'English','domain':'General'})
  self.assertEqual(r.status_code,302)
  q=ResearchQuestion.objects.get(user=self.user)
  self.assertEqual(q.status,'awaiting_engine'); self.assertEqual(q.engine_response,'')
