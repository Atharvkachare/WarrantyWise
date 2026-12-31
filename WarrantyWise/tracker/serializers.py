
from rest_framework import serializers

from .models import Asset, ServiceRecord


class AssetSerializer(serializers.ModelSerializer):

    warranty_status = serializers.ReadOnlyField()

    class Meta:
        model = Asset

        fields = '__all__'

        read_only_fields = [
            'id',
            'created_at',
            'warranty_status',
        ]

    def validate(self, data):

        purchase_date = data.get(
            'purchase_date',
            getattr(self.instance, 'purchase_date', None)
        )

        warranty_end_date = data.get(
            'warranty_end_date',
            getattr(self.instance, 'warranty_end_date', None)
        )

        if purchase_date and warranty_end_date:
            if warranty_end_date < purchase_date:
                raise serializers.ValidationError({
                    'warranty_end_date':
                    'Warranty expiry cannot be before purchase date.'
                })

        if data.get('purchase_price', 0) < 0:
            raise serializers.ValidationError({
                'purchase_price': 'Price cannot be negative.'
            })

        return data


class ServiceRecordSerializer(
    serializers.ModelSerializer
):

    asset_name = serializers.CharField(
        source='asset.name',
        read_only=True
    )

    class Meta:
        model = ServiceRecord

        fields = [
            'id',
            'asset',
            'asset_name',
            'service_date',
            'service_provider',
            'description',
            'service_cost',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'created_at',
            'asset_name',
        ]

    def validate_service_cost(self, value):

        if value < 0:
            raise serializers.ValidationError(
                'Service cost cannot be negative.'
            )

        return value
