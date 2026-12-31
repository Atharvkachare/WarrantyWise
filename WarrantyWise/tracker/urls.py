
from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.dashboard,
        name='dashboard'
    ),

    path(
        'assets/',
        views.asset_list,
        name='asset_list'
    ),

    path(
        'assets/add/',
        views.asset_create,
        name='asset_create'
    ),

    path(
        'assets/<int:pk>/',
        views.asset_detail,
        name='asset_detail'
    ),

    path(
        'assets/<int:pk>/edit/',
        views.asset_update,
        name='asset_update'
    ),

    path(
        'assets/<int:pk>/delete/',
        views.asset_delete,
        name='asset_delete'
    ),

    path(
        'assets/<int:pk>/service/add/',
        views.service_create,
        name='service_create'
    ),

]
