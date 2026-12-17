from django.conf import settings
from django.db import models

from apps.common.enums import BookingStatus
from apps.common.models import BaseModel


class Booking(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='bookings')
    room = models.ForeignKey('rooms.Room', on_delete=models.PROTECT, related_name='bookings')
    check_in = models.DateField()
    check_out = models.DateField()
    guests = models.PositiveSmallIntegerField(default=1)
    note = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=BookingStatus.choices, default=BookingStatus.PENDING)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Booking {self.pk} - phòng {self.room}'