from django import forms
from .models import Asset, AssetCategory, AssetAllocation, TransferRequest, Maintenance

class AssetCategoryForm(forms.ModelForm):
    class Meta:
        model = AssetCategory
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full px-4 py-2 rounded-lg border border-outline-variant bg-surface text-on-surface focus:ring-2 focus:ring-primary outline-none'}),
            'description': forms.Textarea(attrs={'class': 'w-full px-4 py-2 rounded-lg border border-outline-variant bg-surface text-on-surface focus:ring-2 focus:ring-primary outline-none', 'rows': 3}),
        }

class AssetForm(forms.ModelForm):
    class Meta:
        model = Asset
        fields = ['name', 'asset_tag', 'category', 'status', 'purchase_date', 'purchase_cost']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input'}),
            'asset_tag': forms.TextInput(attrs={'class': 'form-input'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'purchase_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'purchase_cost': forms.NumberInput(attrs={'class': 'form-input', 'step': '0.01'}),
        }
        # In a real scenario with Tailwind, we'd add custom CSS classes like above.
        # Keeping it minimal but functional here.

class AssetAllocationForm(forms.ModelForm):
    class Meta:
        model = AssetAllocation
        fields = ['asset', 'employee', 'return_date', 'status']
        widgets = {
            'asset': forms.Select(attrs={'class': 'form-select'}),
            'employee': forms.Select(attrs={'class': 'form-select'}),
            'return_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

class TransferRequestForm(forms.ModelForm):
    class Meta:
        model = TransferRequest
        fields = ['asset', 'from_employee', 'to_employee', 'reason']
        widgets = {
            'asset': forms.Select(attrs={'class': 'form-select'}),
            'from_employee': forms.Select(attrs={'class': 'form-select'}),
            'to_employee': forms.Select(attrs={'class': 'form-select'}),
            'reason': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
        }

class MaintenanceForm(forms.ModelForm):
    class Meta:
        model = Maintenance
        fields = ['asset', 'description', 'cost', 'end_date', 'status']
        widgets = {
            'asset': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
            'cost': forms.NumberInput(attrs={'class': 'form-input', 'step': '0.01'}),
            'end_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }
