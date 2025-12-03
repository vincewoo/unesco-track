from django.test import TestCase, Client
from django.contrib.auth.models import User
from .models import WorldHeritageSite, UserSiteEntry
import json

class CoreTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='password')
        self.site = WorldHeritageSite.objects.create(
            site_id=1,
            name="Test Site",
            description="A test site",
            latitude=10.0,
            longitude=20.0,
            category="Natural",
            country="Test Country",
            region="Test Region"
        )

    def test_site_list_api(self):
        response = self.client.get('/api/sites/')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data['sites']), 1)
        self.assertEqual(data['sites'][0]['name'], "Test Site")

    def test_update_status_login_required(self):
        response = self.client.post(f'/api/sites/{self.site.site_id}/status/',
                                    json.dumps({'status': 'visited'}),
                                    content_type='application/json')
        self.assertNotEqual(response.status_code, 200) # Should redirect or 403

    def test_update_status_flow(self):
        self.client.login(username='testuser', password='password')

        # Mark as visited
        response = self.client.post(f'/api/sites/{self.site.site_id}/status/',
                                    json.dumps({'status': 'visited'}),
                                    content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertTrue(UserSiteEntry.objects.filter(user=self.user, site=self.site, status='visited').exists())

        # Check metrics
        response = self.client.get('/api/metrics/')
        data = response.json()
        self.assertEqual(data['total_visited'], 1)
        self.assertEqual(data['by_country'][0]['count'], 1)

        # Change to want_to_visit
        response = self.client.post(f'/api/sites/{self.site.site_id}/status/',
                                    json.dumps({'status': 'want_to_visit'}),
                                    content_type='application/json')
        self.assertTrue(UserSiteEntry.objects.filter(user=self.user, site=self.site, status='want_to_visit').exists())

        # Remove status
        response = self.client.post(f'/api/sites/{self.site.site_id}/status/',
                                    json.dumps({'status': None}),
                                    content_type='application/json')
        self.assertFalse(UserSiteEntry.objects.filter(user=self.user, site=self.site).exists())
