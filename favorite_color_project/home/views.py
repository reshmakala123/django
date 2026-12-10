from django.shortcuts import render

def color_form(request):
    return render(request, 'color_form.html')

def result(request):
    name = request.POST.get('name')
    color = request.POST.get('color')

    form_data = request.POST

    return render(request, 'result.html', {
        'name': name,
        'color': color,
        'form_data': form_data
    })
# Create your views here.
