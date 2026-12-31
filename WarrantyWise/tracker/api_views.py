
from datetime import timedelta

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from django.utils import timezone

from .models import Asset, ServiceRecord

from .serializers import (
    AssetSerializer,
    ServiceRecordSerializer
)


class AssetViewSet(viewsets.ModelViewSet):

    queryset = Asset.objects.all()

    serializer_class = AssetSerializer

    @action(
        detail=False,
        methods=['get'],
        url_path='expiring-soon'
    )
    def expiring_soon(self, request):

        today = timezone.localdate()

        assets = self.queryset.filter(
            warranty_end_date__gte=today,
            warranty_end_date__lte=today + timedelta(days=30)
        )

        serializer = self.get_serializer(
            assets,
            many=True
        )

        return Response(serializer.data)


class ServiceRecordViewSet(
    viewsets.ModelViewSet
):

    queryset = ServiceRecord.objects.select_related(
        'asset'
    ).all()

    serializer_class = ServiceRecordSerializer
