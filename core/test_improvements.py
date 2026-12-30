from django.contrib.auth.models import User
from django.test import TestCase, override_settings


class ImprovementTests(TestCase):
    def test_duplicate_email_is_rejected(self):
        User.objects.create_user('first', 'asha@example.com', 'Strong-pass-123!')
        response = self.client.post('/accounts/register/', {
            'username': 'second', 'email': 'ASHA@example.com',
            'password1': 'Strong-pass-123!', 'password2': 'Strong-pass-123!'})
        self.assertContains(response, 'already exists')
        self.assertEqual(User.objects.count(), 1)

    @override_settings(DEBUG=False)
    def test_custom_404(self):
        self.assertContains(self.client.get('/missing/'), 'Back to home', status_code=404)

    def test_invalid_phone_is_rejected(self):
        response = self.client.post('/enquiries/', {'name': 'A', 'email': 'a@example.com', 'phone': 'abc'})
        self.assertIn('phone', response.context['form'].errors)

    def test_header_has_account_links(self):
        self.assertContains(self.client.get('/'), '/accounts/login/')

    def test_requests_are_private_in_admin(self):
        for path in ('membership_enquiries/membershipenquiry', 'gym_tours/gymtourrequest',
                     'personal_training/personaltrainingrequest'):
            self.assertEqual(self.client.get(f'/admin/{path}/').status_code, 302)
