# accounts/forms.py
# Remove CustomUserCreationForm or any form that references accounts.CustomUser
# Use users.CustomUser in forms instead

from django import forms
from users.models import CustomUser  # the single user model

class ProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ["username", "email"]  # or other profile fields
