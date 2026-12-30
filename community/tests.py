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
