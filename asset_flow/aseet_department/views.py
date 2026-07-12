from django.shortcuts import render

def index(request):
    return render(request, 'aseet_department/templates/system_activitylog.html')

def render_template(request, template_name):
    if not template_name.endswith('.html'):
        template_name += '.html'
    return render(request, f'aseet_department/templates/{template_name}')
