from django.db import models
from django.contrib.auth.models import User

class AssetCategory(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Asset(models.Model):
    STATUS_CHOICES = (
        ('Available', 'Available'),
        ('Allocated', 'Allocated'),
        ('Maintenance', 'Maintenance'),
        ('Retired', 'Retired'),
    )
    
    name = models.CharField(max_length=200)
    asset_tag = models.CharField(max_length=100, unique=True)
    category = models.ForeignKey(AssetCategory, on_delete=models.CASCADE, related_name='assets')
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Available')
    purchase_date = models.DateField(blank=True, null=True)
    purchase_cost = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.asset_tag} - {self.name}"

class AssetAllocation(models.Model):
    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Returned', 'Returned'),
    )
    
    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name='allocations')
    employee = models.ForeignKey('aseet_employee.Employee', on_delete=models.CASCADE, related_name='asset_allocations')
    allocated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='allocations_made')
    allocated_date = models.DateTimeField(auto_now_add=True)
    return_date = models.DateTimeField(blank=True, null=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Active')
    
    def __str__(self):
        return f"{self.asset} allocated to {self.employee}"

class TransferRequest(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    )
    
    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name='transfer_requests')
    from_employee = models.ForeignKey('aseet_employee.Employee', on_delete=models.CASCADE, related_name='transfers_initiated')
    to_employee = models.ForeignKey('aseet_employee.Employee', on_delete=models.CASCADE, related_name='transfers_received')
    reason = models.TextField()
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Pending')
    requested_date = models.DateTimeField(auto_now_add=True)
    resolved_date = models.DateTimeField(blank=True, null=True)
    resolved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='resolved_transfers')
    
    def __str__(self):
        return f"Transfer {self.asset} from {self.from_employee} to {self.to_employee}"

class Maintenance(models.Model):
    STATUS_CHOICES = (
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
    )
    
    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name='maintenance_records')
    description = models.TextField()
    cost = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    start_date = models.DateField(auto_now_add=True)
    end_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='In Progress')
    
    def __str__(self):
        return f"Maintenance for {self.asset}"

class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.user.username}"
