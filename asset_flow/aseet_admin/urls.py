from django.urls import path
from . import views

app_name = 'aseet_admin'

urlpatterns = [
    path('', views.index, name='index'),
    path('asset_category.html', views.asset_category_list, name='asset_category_list'),
    path('<str:template_name>', views.render_template, name='render_template'),
]
