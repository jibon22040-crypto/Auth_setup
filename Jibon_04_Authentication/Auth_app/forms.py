from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from .models import UserModel, ProfileModel

class RegisterForm(UserCreationForm):
    class Meta:
        model = UserModel
        fields = ['username', 'email', 'user_type', 'password1', 'password2']

class LoginForm(AuthenticationForm):
    pass

class ProfileForm(forms.ModelForm):
    class Meta:
        model = ProfileModel
        fields = ['full_name', 'phone', 'address', 'profile_pic']

class CustomPasswordChangeForm(PasswordChangeForm):
    pass
