from django.db import models

from simpleapp.models.user_model import User
from userapps.fields import UID


class DeployedApp(models.Model):
    """
    Represents an application that has been deployed.
    Each deployed app has a unique ID, an owner, and an active status.
    """

    id = UID(
        format="app_{uid}",
    )
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
    )
    active = models.BooleanField(
        default=True,
    )

    def __str__(self):
        return f"DeployedApp {self.id} (Owner: {self.owner.username if hasattr(self, 'owner') and self.owner is not None else 'N/A'}) -> {'ACTIVE' if self.active else 'INACTIVE'}"
