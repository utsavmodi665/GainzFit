from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class Week1ProjectTests(TestCase):
    def test_public_pages_load(self):
        names = (
            "core:home",
            "fitness_programs:index",
            "trainers:index",
            "membership_enquiries:index",
            "gym_tours:index",
            "personal_training:index",
            "accounts:login",
            "accounts:register",
        )
        for name in names:
            with self.subTest(url_name=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)

    def test_member_page_requires_login(self):
        response = self.client.get(reverse("members:index"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("accounts:login"), response.url)

    def test_staff_page_requires_staff_access(self):
        response = self.client.get(reverse("administration:index"))
        self.assertEqual(response.status_code, 302)

        member = User.objects.create_user(username="member", password="Strong-pass-123")
        self.client.force_login(member)
        self.assertEqual(self.client.get(reverse("administration:index")).status_code, 302)

        staff = User.objects.create_user(
            username="staff", password="Strong-pass-123", is_staff=True
        )
        self.client.force_login(staff)
        self.assertEqual(self.client.get(reverse("administration:index")).status_code, 200)

    def test_registration_rejects_empty_and_invalid_data(self):
        for data in ({}, {
            "username": "newuser",
            "email": "not-an-email",
            "password1": "abc",
            "password2": "different",
        }):
            response = self.client.post(reverse("accounts:register"), data)
            self.assertEqual(response.status_code, 200)
            self.assertTrue(response.context["form"].errors)
        self.assertEqual(User.objects.count(), 0)

    def test_registration_creates_user_and_redirects(self):
        response = self.client.post(reverse("accounts:register"), {
            "username": "asha",
            "email": "asha@example.com",
            "password1": "Strong-pass-123!",
            "password2": "Strong-pass-123!",
        })
        self.assertRedirects(response, reverse("members:index"))
        self.assertTrue(User.objects.filter(username="asha").exists())

    def test_invalid_login_shows_form_error(self):
        response = self.client.post(reverse("accounts:login"), {
            "username": "missing-user",
            "password": "incorrect-password",
        })
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)


class Week2PublicWebsiteTests(TestCase):
    def test_week2_information_pages_load(self):
        for name in ('core:home', 'core:about', 'core:facilities', 'fitness_programs:index', 'core:coaching', 'core:contact'):
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)

    def test_membership_enquiry_valid_and_invalid_submissions(self):
        from membership_enquiries.models import MembershipEnquiry
        url = reverse('membership_enquiries:index')
        bad = self.client.post(url, {'name': '', 'email': 'wrong'})
        self.assertEqual(bad.status_code, 200)
        self.assertTrue(bad.context['form'].errors)
        good = self.client.post(url, {'name': 'Test Member', 'email': 'test@example.com', 'phone': '9999999999', 'membership_interest': 'General', 'message': 'Please share details'})
        self.assertRedirects(good, url)
        self.assertEqual(MembershipEnquiry.objects.count(), 1)

    def test_gym_tour_valid_and_past_date_rejected(self):
        from django.utils import timezone
        from datetime import timedelta
        from gym_tours.models import GymTourRequest
        url = reverse('gym_tours:index')
        bad = self.client.post(url, {'name': 'Test Visitor', 'email': 'visitor@example.com', 'preferred_date': '2020-01-01', 'preferred_time': 'Morning'})
        self.assertEqual(bad.status_code, 200)
        self.assertTrue(bad.context['form'].errors)
        good = self.client.post(url, {'name': 'Test Visitor', 'email': 'visitor@example.com', 'preferred_date': (timezone.localdate() + timedelta(days=2)).isoformat(), 'preferred_time': 'Morning'})
        self.assertRedirects(good, url)
        self.assertEqual(GymTourRequest.objects.count(), 1)

    def test_personal_training_request_saves(self):
        from personal_training.models import PersonalTrainingRequest
        url = reverse('personal_training:index')
        bad = self.client.post(url, {'name': '', 'email': 'invalid', 'goal': ''})
        self.assertEqual(bad.status_code, 200)
        self.assertTrue(bad.context['form'].errors)
        good = self.client.post(url, {'name': 'Test Client', 'email': 'client@example.com', 'goal': 'Build strength', 'preferred_time': 'Evening'})
        self.assertRedirects(good, url)
        self.assertEqual(PersonalTrainingRequest.objects.count(), 1)
