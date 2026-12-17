from django.db import models

from apps.common.enums import RoomStatus
from apps.common.models import BaseModel


class RoomType(BaseModel):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    capacity = models.PositiveSmallIntegerField(default=2)
    amenities = models.TextField(blank=True)
    image = models.ImageField(upload_to='rooms/', null=True, blank=True)

    def __str__(self):
        return self.name


class Room(BaseModel):
    room_type = models.ForeignKey(RoomType, on_delete=models.PROTECT, related_name='rooms')
    number = models.CharField(max_length=10, unique=True)
    floor = models.PositiveSmallIntegerField(default=1)
    status = models.CharField(max_length=20, choices=RoomStatus.choices, default=RoomStatus.AVAILABLE)

    class Meta:
        ordering = ['number']

    def __str__(self):
        return self.number