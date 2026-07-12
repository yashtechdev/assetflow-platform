from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('aseet-admin/', include('aseet_admin.urls')),
    path('manager/', include('aseet_manager.urls')),
    path('department/', include('aseet_department.urls')),
    path('employee/', include('aseet_employee.urls')),
    path('accounts/', include('accounts.urls')),
]
