from django.shortcuts import render
from .forms import LoginForm

def login(request):
    message = ""

    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email']
            message = "Thank you! " + email
            form = LoginForm()
    else:
        form = LoginForm()

    return render(request, 'login.html', {
        'form': form,
        'message': message
    })
# Create your views here.
