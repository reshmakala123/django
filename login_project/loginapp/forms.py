from django import forms

class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(min_length=6)

    def clean_email(self):
        email = self.cleaned_data['email']

        if email.endswith('@gmail.com'):
            raise forms.ValidationError("Gmail is not allowed")

        return email