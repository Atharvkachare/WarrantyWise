
from datetime import timedelta

from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.db.models import Q, Sum
from django.utils import timezone

from .models import Asset, ServiceRecord
from .forms import AssetForm, ServiceRecordForm


def dashboard(request):

    today = timezone.localdate()

    total_assets = Asset.objects.count()

    active_warranties = Asset.objects.filter(
        warranty_end_date__gt=today + timedelta(days=30)
    ).count()

    expiring_soon = Asset.objects.filter(
        warranty_end_date__gte=today,
        warranty_end_date__lte=today + timedelta(days=30)
    ).count()

    expired_warranties = Asset.objects.filter(
        warranty_end_date__lt=today
    ).count()

    total_service_cost = (
        ServiceRecord.objects.aggregate(
            total=Sum('service_cost')
        )['total'] or 0
    )

    recent_assets = Asset.objects.all()[:5]

    expiring_assets = Asset.objects.filter(
        warranty_end_date__gte=today,
        warranty_end_date__lte=today + timedelta(days=30)
    )

    context = {
        'total_assets': total_assets,
        'active_warranties': active_warranties,
        'expiring_soon': expiring_soon,
        'expired_warranties': expired_warranties,
        'total_service_cost': total_service_cost,
        'recent_assets': recent_assets,
        'expiring_assets': expiring_assets,
    }

    return render(
        request,
        'tracker/dashboard.html',
        context
    )


def asset_list(request):

    query = request.GET.get('search', '')

    assets = Asset.objects.all()

    if query:
        assets = assets.filter(
            Q(name__icontains=query) |
            Q(brand__icontains=query) |
            Q(serial_number__icontains=query)
        )

    context = {
        'assets': assets,
        'query': query,
    }

    return render(
        request,
        'tracker/asset_list.html',
        context
    )


def asset_create(request):

    if request.method == 'POST':
        form = AssetForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('asset_list')

    else:
        form = AssetForm()

    return render(
        request,
        'tracker/asset_form.html',
        {
            'form': form,
            'page_title': 'Register New Product'
        }
    )


def asset_detail(request, pk):

    asset = get_object_or_404(
        Asset,
        pk=pk
    )

    service_records = asset.service_records.all()

    return render(
        request,
        'tracker/asset_detail.html',
        {
            'asset': asset,
            'service_records': service_records,
        }
    )


def asset_update(request, pk):

    asset = get_object_or_404(
        Asset,
        pk=pk
    )

    if request.method == 'POST':

        form = AssetForm(
            request.POST,
            instance=asset
        )

        if form.is_valid():
            form.save()
            return redirect(
                'asset_detail',
                pk=asset.pk
            )

    else:
        form = AssetForm(instance=asset)

    return render(
        request,
        'tracker/asset_form.html',
        {
            'form': form,
            'page_title': 'Update Product'
        }
    )


def asset_delete(request, pk):

    asset = get_object_or_404(
        Asset,
        pk=pk
    )

    if request.method == 'POST':
        asset.delete()
        return redirect('asset_list')

    return render(
        request,
        'tracker/asset_confirm_delete.html',
        {
            'asset': asset
        }
    )


def service_create(request, pk):

    asset = get_object_or_404(
        Asset,
        pk=pk
    )

    if request.method == 'POST':

        form = ServiceRecordForm(request.POST)

        if form.is_valid():

            service = form.save(commit=False)
            service.asset = asset
            service.save()

            return redirect(
                'asset_detail',
                pk=asset.pk
            )

    else:
        form = ServiceRecordForm()

    return render(
        request,
        'tracker/asset_form.html',
        {
            'form': form,
            'page_title': 'Add Service Record'
        }
    )
