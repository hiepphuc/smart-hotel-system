from django.contrib import admin

from .models import Invoice, Payment


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'booking', 'total_amount', 'is_emailed')
    list_filter = ('is_emailed',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'invoice', 'method', 'amount', 'status', 'paid_at')
    list_filter = ('method', 'status')