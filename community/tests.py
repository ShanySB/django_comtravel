from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from destinations.models import Destination
from .models import TravelTip


class TravelTipOwnershipTest(TestCase):
    """
    Test that travel tip authorship cannot be manipulated.
    """

    def setUp(self):
        self.user_a = User.objects.create_user(
            username="testuser_a",
            password="TestPassword123!"
        )

        self.user_b = User.objects.create_user(
            username="testuser_b",
            password="TestPassword123!"
        )

        self.destination = Destination.objects.create(
            name="Jamaica",
            slug="jamaica",
            country="Jamaica",
            description="Test destination."
        )

    def test_user_cannot_assign_another_author(self):
        """
        Verify that a submitted author ID cannot override
        the authenticated user.
        """
        self.client.force_login(self.user_a)

        response = self.client.post(
            reverse("community:create_travel_tip"),
            {
                "destination": self.destination.id,
                "title": "Test Travel Tip",
                "body": "This is a test travel tip.",
                "author": self.user_b.id,
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(TravelTip.objects.count(), 1)

        travel_tip = TravelTip.objects.get(
            title="Test Travel Tip"
        )

        self.assertEqual(travel_tip.author, self.user_a)
        self.assertNotEqual(travel_tip.author, self.user_b)


class TravelTipEditTest(TestCase):
    """
    Test travel tip editing and server-side
    ownership restrictions.
    """

    def setUp(self):
        self.user_a = User.objects.create_user(
            username="testuser_a",
            password="TestPassword123!"
        )

        self.user_b = User.objects.create_user(
            username="testuser_b",
            password="TestPassword123!"
        )

        self.destination = Destination.objects.create(
            name="Jamaica",
            slug="jamaica",
            country="Jamaica",
            description="Test destination."
        )

        self.travel_tip = TravelTip.objects.create(
            author=self.user_a,
            destination=self.destination,
            title="Original Travel Tip",
            body="Original travel tip content.",
            approved=True
        )

        self.edit_url = reverse(
            "community:edit_travel_tip",
            args=[self.travel_tip.id]
        )

    def test_owner_can_edit_travel_tip(self):
        """
        Verify that the owner can update their travel tip
        and that approval is reset.
        """
        self.client.force_login(self.user_a)

        response = self.client.post(
            self.edit_url,
            {
                "title": "Updated Travel Tip",
                "body": "Updated travel tip content."
            }
        )

        self.assertEqual(response.status_code, 302)

        self.travel_tip.refresh_from_db()

        self.assertEqual(
            self.travel_tip.title,
            "Updated Travel Tip"
        )
        self.assertEqual(
            self.travel_tip.body,
            "Updated travel tip content."
        )
        self.assertEqual(
            self.travel_tip.author,
            self.user_a
        )
        self.assertEqual(
            self.travel_tip.destination,
            self.destination
        )
        self.assertFalse(self.travel_tip.approved)
        self.assertEqual(TravelTip.objects.count(), 1)

    def test_other_user_cannot_access_edit_form(self):
        """
        Verify that another user cannot access
        the travel tip edit form.
        """
        self.client.force_login(self.user_b)

        response = self.client.get(self.edit_url)

        self.assertEqual(response.status_code, 404)

    def test_other_user_cannot_update_travel_tip(self):
        """
        Verify that another user cannot modify
        an existing travel tip.
        """
        self.client.force_login(self.user_b)

        response = self.client.post(
            self.edit_url,
            {
                "title": "Unauthorised Update",
                "body": "Unauthorised content."
            }
        )

        self.assertEqual(response.status_code, 404)

        self.travel_tip.refresh_from_db()

        self.assertEqual(
            self.travel_tip.title,
            "Original Travel Tip"
        )
        self.assertEqual(
            self.travel_tip.body,
            "Original travel tip content."
        )
        self.assertEqual(
            self.travel_tip.author,
            self.user_a
        )
        self.assertTrue(self.travel_tip.approved)
        self.assertEqual(TravelTip.objects.count(), 1)
