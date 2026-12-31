
from rest_framework.routers import DefaultRouter

from .api_views import (
    AssetViewSet,
    ServiceRecordViewSet
)

router = DefaultRouter()

router.register(
    'assets',
    AssetViewSet,
    basename='asset'
)

router.register(
    'service-records',
    ServiceRecordViewSet,
    basename='service-record'
)

urlpatterns = router.urls
