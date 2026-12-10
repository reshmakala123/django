from django.shortcuts import render

def username(request):
    return render(request, 'username.html')

def result(request):
    name = request.GET.get('username')

    return render(request, 'result.html', {
        'name': name,
        'form_data': request.GET
    })
# Create your views here.
