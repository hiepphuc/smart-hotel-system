from django.db import models

from apps.common.enums import ServiceBookingStatus, ServiceCategory
from apps.common.models import BaseModel


class Service(BaseModel):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=ServiceCategory.choices)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class ServiceBooking(BaseModel):
    booking = models.ForeignKey('bookings.Booking', on_delete=models.PROTECT, related_name='service_bookings')
    service = models.ForeignKey(Service, on_delete=models.PROTECT, related_name='service_bookings')
    quantity = models.PositiveSmallIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    scheduled_at = models.DateTimeField()
    status = models.CharField(max_length=20, choices=ServiceBookingStatus.choices, default=ServiceBookingStatus.PENDING)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.service} - booking {self.booking_id}'