from django.contrib import admin
from .models import AssetCategory, Asset, AssetAllocation, TransferRequest, Maintenance, Notification

@admin.register(AssetCategory)
class AssetCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at', 'updated_at')
    search_fields = ('name',)

@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ('asset_tag', 'name', 'category', 'status', 'purchase_date')
    list_filter = ('status', 'category')
    search_fields = ('name', 'asset_tag')

@admin.register(AssetAllocation)
class AssetAllocationAdmin(admin.ModelAdmin):
    list_display = ('asset', 'employee', 'allocated_date', 'status')
    list_filter = ('status',)
    search_fields = ('asset__name', 'employee__user__username')

@admin.register(TransferRequest)
class TransferRequestAdmin(admin.ModelAdmin):
    list_display = ('asset', 'from_employee', 'to_employee', 'status', 'requested_date')
    list_filter = ('status',)
    search_fields = ('asset__name', 'from_employee__user__username', 'to_employee__user__username')

@admin.register(Maintenance)
class MaintenanceAdmin(admin.ModelAdmin):
    list_display = ('asset', 'start_date', 'status', 'cost')
    list_filter = ('status',)

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'message', 'is_read', 'created_at')
    list_filter = ('is_read',)
