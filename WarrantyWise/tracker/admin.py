from django.contrib import admin
from .models import Asset, ServiceRecord


@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'brand',
        'category',
        'serial_number',
        'warranty_end_date',
        'warranty_status',
    )

    search_fields = (
        'name',
        'brand',
        'serial_number',
    )

    list_filter = (
        'category',
        'warranty_end_date',
    )


@admin.register(ServiceRecord)
class ServiceRecordAdmin(admin.ModelAdmin):

    list_display = (
        'asset',
        'service_date',
        'service_provider',
        'service_cost',
    )

    search_fields = (
        'asset__name',
        'service_provider',
    )