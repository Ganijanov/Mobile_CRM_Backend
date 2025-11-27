from django.db import models
from ..models import User
from apps.store.models import WorkShift

class SellerProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="seller_profile"
    )

    salary = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    rating = models.FloatField(default=0)
    punctuality = models.FloatField(default=0)  # 0–100%
    store_id = models.IntegerField(null=True, blank=True)
    hired_at = models.DateTimeField(auto_now_add=True)
    work_shift = models.ForeignKey(
        "store.WorkShift",
        on_delete=models.SET_NULL,
        null=True, blank=True
    )
    def __str__(self):
        return f"Seller Profile: {self.user.full_name}"

