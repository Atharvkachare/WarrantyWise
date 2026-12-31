
from django import forms
from .models import Asset, ServiceRecord


class AssetForm(forms.ModelForm):

    class Meta:
        model = Asset

        fields = [
            'name',
            'brand',
            'category',
            'model_number',
            'serial_number',
            'purchase_date',
            'warranty_end_date',
            'purchase_price',
            'notes',
        ]

        widgets = {
            'purchase_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'warranty_end_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'notes': forms.Textarea(
                attrs={'rows': 4}
            ),
        }

    def clean(self):
        cleaned_data = super().clean()

        purchase_date = cleaned_data.get('purchase_date')
        warranty_end_date = cleaned_data.get('warranty_end_date')
        purchase_price = cleaned_data.get('purchase_price')

        if purchase_date and warranty_end_date:
            if warranty_end_date < purchase_date:
                self.add_error(
                    'warranty_end_date',
                    'Warranty expiry cannot be before purchase date.'
                )

        if purchase_price is not None and purchase_price < 0:
            self.add_error(
                'purchase_price',
                'Price cannot be negative.'
            )

        return cleaned_data


class ServiceRecordForm(forms.ModelForm):

    class Meta:
        model = ServiceRecord

        fields = [
            'service_date',
            'service_provider',
            'description',
            'service_cost',
        ]

        widgets = {
            'service_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }
