from django.db import models
from ..models import User

class OwnerProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="owner_profile"
    )

    company_name = models.CharField(max_length=255, blank=True, null=True)
    multi_store_enabled = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Owner Profile: {self.user.full_name}"
