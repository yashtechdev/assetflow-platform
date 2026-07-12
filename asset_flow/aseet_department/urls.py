from django.urls import path
from . import views

app_name = 'aseet_department'

urlpatterns = [
    path('', views.index, name='index'),
    path('<str:template_name>', views.render_template, name='render_template'),
]
