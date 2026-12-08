from django.shortcuts import render
from .forms import RegistrationForm

def register(request):
    message = ""

    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data['full_name']
            message = "Thanks for registering, " + name
            form = RegistrationForm()
    else:
        form = RegistrationForm()

    return render(request, 'register.html', {
        'form': form,
        'message': message
    })
# Create your views here.
