from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from .models import Event
from rest_framework import status
import datetime
from django.utils import timezone

class EventTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='alice', password='pass')
        self.user2 = User.objects.create_user(username='bob', password='pass')

    def test_create_event(self):
        self.client.login(username='alice', password='pass')
        url = reverse('event-list')
        data = {
            'title': 'Test Event',
            'description': 'Desc',
            'location': 'Online',
            'start_time': (timezone.now() + datetime.timedelta(days=1)).isoformat(),
            'end_time': (timezone.now() + datetime.timedelta(days=1, hours=2)).isoformat(),
            'is_public': True
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Event.objects.count(), 1)
