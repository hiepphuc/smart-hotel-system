from django.conf import settings
from django.db import models

from apps.common.enums import PaymentMethod, PaymentStatus
from apps.common.models import BaseModel


class Invoice(BaseModel):
    booking = models.OneToOneField('bookings.Booking', on_delete=models.PROTECT, related_name='invoice')
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    is_emailed = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Hóa đơn {self.pk} - booking {self.booking_id}'


class Payment(BaseModel):
    invoice = models.ForeignKey(Invoice, on_delete=models.PROTECT, related_name='payments')
    method = models.CharField(max_length=20, choices=PaymentMethod.choices)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=PaymentStatus.choices, default=PaymentStatus.PENDING)
    transaction_id = models.CharField(max_length=100, blank=True)
    paid_at = models.DateTimeField(null=True, blank=True)
    confirmed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='confirmed_payments',
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Thanh toán {self.pk} - {self.get_method_display()}'