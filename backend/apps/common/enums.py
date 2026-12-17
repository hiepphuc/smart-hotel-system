from django.db import models


class Role(models.TextChoices):
    CUSTOMER = 'customer', 'Khách hàng'
    RECEPTIONIST = 'receptionist', 'Lễ tân'
    HOUSEKEEPER = 'housekeeper', 'Dọn phòng'
    ACCOUNTANT = 'accountant', 'Kế toán'
    MANAGER = 'manager', 'Quản lý'


class RoomStatus(models.TextChoices):
    AVAILABLE = 'available', 'Trống'
    BOOKED = 'booked', 'Đã đặt'
    OCCUPIED = 'occupied', 'Đang ở'
    CLEANING = 'cleaning', 'Đang dọn'
    MAINTENANCE = 'maintenance', 'Bảo trì'


class BookingStatus(models.TextChoices):
    PENDING = 'pending', 'Chờ xác nhận'
    CONFIRMED = 'confirmed', 'Đã xác nhận'
    CHECKED_IN = 'checked_in', 'Đã nhận phòng'
    CHECKED_OUT = 'checked_out', 'Đã trả phòng'
    CANCELLED = 'cancelled', 'Đã hủy'


class ServiceCategory(models.TextChoices):
    SPA = 'spa', 'Spa'
    RESTAURANT = 'restaurant', 'Nhà hàng'
    AIRPORT_TRANSFER = 'airport_transfer', 'Đưa đón sân bay'


class ServiceBookingStatus(models.TextChoices):
    PENDING = 'pending', 'Chờ xác nhận'
    CONFIRMED = 'confirmed', 'Đã xác nhận'
    COMPLETED = 'completed', 'Đã hoàn thành'
    CANCELLED = 'cancelled', 'Đã hủy'


class PaymentMethod(models.TextChoices):
    CASH = 'cash', 'Tiền mặt tại quầy'
    CARD = 'card', 'Thẻ ngân hàng'
    EWALLET = 'ewallet', 'Ví điện tử'


class PaymentStatus(models.TextChoices):
    PENDING = 'pending', 'Chờ thanh toán'
    SUCCESS = 'success', 'Thành công'
    FAILED = 'failed', 'Thất bại'