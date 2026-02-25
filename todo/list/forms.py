from django import forms
from .models import CustomUser, Task
from django.contrib.auth.forms import UserCreationForm

class CustomUserChangeForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'email', 'photo']

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, help_text='Required. Enter a valid email address.', label="Email address")
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password1', 'password2']

class TaskCreateUpdateForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'status', 'due_date']
        widgets = {'due_date': forms.DateInput(attrs={'type': 'date'})}

