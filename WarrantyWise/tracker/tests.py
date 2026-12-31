
from datetime import date, timedelta

from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status

from .models import Asset, ServiceRecord


class AssetModelTests(TestCase):

    def setUp(self):
        self.asset = Asset.objects.create(
            name="Test Laptop",
            brand="Dell",
            category="Electronics",
            serial_number="TEST-001",
            purchase_date=date.today(),
            warranty_end_date=date.today() + timedelta(days=15),
            purchase_price=50000
        )

    def test_asset_creation(self):
        self.assertEqual(
            Asset.objects.count(),
            1
        )

    def test_warranty_status_expiring_soon(self):
        self.assertEqual(
            self.asset.warranty_status,
            "Expiring Soon"
        )

    def test_service_record_relationship(self):

        ServiceRecord.objects.create(
            asset=self.asset,
            service_date=date.today(),
            service_provider="Dell Service Center",
            description="Hardware inspection",
            service_cost=500
        )

        self.assertEqual(
            self.asset.service_records.count(),
            1
        )


class AssetAPITests(APITestCase):

    def setUp(self):

        self.asset = Asset.objects.create(
            name="Test Laptop",
            brand="Dell",
            category="Electronics",
            serial_number="API-001",
            purchase_date=date.today(),
            warranty_end_date=date.today() + timedelta(days=60),
            purchase_price=50000
        )

    def test_get_assets(self):

        response = self.client.get('/api/assets/')

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_create_asset(self):

        data = {
            "name": "HP Laptop",
            "brand": "HP",
            "category": "Electronics",
            "serial_number": "API-002",
            "purchase_date": str(date.today()),
            "warranty_end_date": str(
                date.today() + timedelta(days=365)
            ),
            "purchase_price": "60000.00"
        }

        response = self.client.post(
            '/api/assets/',
            data,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

    def test_invalid_warranty_date(self):

        data = {
            "name": "Invalid Laptop",
            "brand": "Test",
            "category": "Electronics",
            "serial_number": "API-003",
            "purchase_date": str(date.today()),
            "warranty_end_date": str(
                date.today() - timedelta(days=10)
            ),
            "purchase_price": "1000.00"
        }

        response = self.client.post(
            '/api/assets/',
            data,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )
