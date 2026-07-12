from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import AssetCategory, Asset, AssetAllocation, TransferRequest, Maintenance, Notification
from .forms import AssetCategoryForm, AssetForm, AssetAllocationForm, TransferRequestForm, MaintenanceForm

@login_required(login_url='/accounts/login/')
def index(request):
    total_assets = Asset.objects.count()
    total_categories = AssetCategory.objects.count()
    total_allocations = AssetAllocation.objects.filter(status='Active').count()
    pending_transfers = TransferRequest.objects.filter(status='Pending').count()
    
    context = {
        'total_assets': total_assets,
        'total_categories': total_categories,
        'total_allocations': total_allocations,
        'pending_transfers': pending_transfers,
    }
    return render(request, 'aseet_admin/templates/dashboard.html', context)

# --- Asset Category CRUD ---
@login_required(login_url='/accounts/login/')
def asset_category_list(request):
    categories = AssetCategory.objects.all()
    return render(request, 'aseet_admin/templates/asset_category.html', {'categories': categories})

# Generic Template Fallback
@login_required(login_url='/accounts/login/')
def render_template(request, template_name):
    if not template_name.endswith('.html'):
        template_name += '.html'
    return render(request, f'aseet_admin/templates/{template_name}')
