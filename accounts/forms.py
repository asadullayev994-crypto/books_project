from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser  

class CustomUserCreationForm(UserCreationForm):
    
    email = forms.EmailField(
        required=True, 
        widget=forms.EmailInput(attrs={'placeholder': 'example@gmail.com', 'class': 'form-control'})
    )
    phone_number = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'placeholder': '+998901234567', 'class': 'form-control'})
    )

    class Meta(UserCreationForm.Meta):
        model = CustomUser 
        fields = ('username', 'email', 'phone_number')
   
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if CustomUser.objects.filter(email=email).exists():
            raise forms.ValidationError("Ushbu email manzili allaqachon ro'yxatdan o'tgan!")
        return email