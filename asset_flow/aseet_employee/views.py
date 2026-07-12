from django.shortcuts import render

def index(request):
    return render(request, 'aseet_employee/templates/dashboard.html')

def render_template(request, template_name):
    if not template_name.endswith('.html'):
        template_name += '.html'
    return render(request, f'aseet_employee/templates/{template_name}')
