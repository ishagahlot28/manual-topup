from django.db import models

class TopupOrder(models.Model):
    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("PROCESSING", "Processing"),
        ("COMPLETED", "Completed"),
    ]
    game_uid = models.CharField(max_length=128)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_utr = models.CharField(max_length=128, blank=True, null=True)
    payment_screenshot = models.ImageField(upload_to="screenshots/", blank=True, null=True)
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default="PENDING")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.game_uid} - {self.amount} ({self.status})"
