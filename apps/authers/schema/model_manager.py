from django.db import models
from ..models import User
from apps.store.models import Store

class ManagerProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="manager_profile"
    )

    store_id = models.ForeignKey(Store, on_delete=models.CASCADE, null=True, blank=True)
    permissions = models.JSONField(default=dict)  

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Manager Profile: {self.user.firs_name} {self.user.last_name}"
