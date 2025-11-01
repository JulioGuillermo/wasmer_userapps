from django.contrib.auth.models import AbstractUser
from django.db import models

from userapps.fields import UID


class UserPlan(models.TextChoices):
    """
    Represents the available subscription plans for a user.
    """

    HOBBY = "HOB", "Hobby"
    PRO = "PRO", "Pro"


class User(AbstractUser):
    """
    Represents a user in the system.
    Each user has a unique ID, a username, and a subscription plan.
    """

    id = UID(
        format="u_{uid}",
    )
    plan = models.CharField(
        max_length=3,
        choices=UserPlan.choices,
        default=UserPlan.HOBBY,
    )

    def __str__(self):
        return f"User {self.id} ({self.username}) -> {self.plan}"
