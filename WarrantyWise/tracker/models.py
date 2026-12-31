
from django.db import models
from django.utils import timezone
from datetime import timedelta

class Asset(models.Model):

    CATEGORY_CHOICES = [
        ('Electronics', 'Electronics'),
        ('Home Appliances', 'Home Appliances'),
        ('Furniture', 'Furniture'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=150)
    brand = models.CharField(max_length=100)
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    model_number = models.CharField(
        max_length=100,
        blank=True
    )

    serial_number = models.CharField(
        max_length=100,
        unique=True
    )

    purchase_date = models.DateField()
    warranty_end_date = models.DateField()

    purchase_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['warranty_end_date']

    def __str__(self):
        return f"{self.name} - {self.brand}"

    @property
    def warranty_status(self):

        today = timezone.localdate()

        if self.warranty_end_date < today:
            return "Expired"

        if self.warranty_end_date <= today + timedelta(days=30):
            return "Expiring Soon"

        return "Active"


class ServiceRecord(models.Model):

    asset = models.ForeignKey(
        Asset,
        on_delete=models.CASCADE,
        related_name='service_records'
    )

    service_date = models.DateField()

    service_provider = models.CharField(
        max_length=150
    )

    description = models.TextField()

    service_cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-service_date']

    def __str__(self):
        return f"{self.asset.name} - {self.service_date}"
