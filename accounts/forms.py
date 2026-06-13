from django import forms

from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm
)

from .models import User


class RegisterForm(UserCreationForm):

    class Meta:

        model = User

        fields = [
            'username',
            'email',
            'user_type',
            'password1',
            'password2'
        ]


class LoginForm(AuthenticationForm):

    username = forms.CharField()

    password = forms.CharField(
        widget=forms.PasswordInput
    )

class UpdateProfileForm(forms.ModelForm):

    class Meta:

        model = User

        fields = [
            'username',
            'email'
        ]