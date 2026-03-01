from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, MaintenanceLog

class CustomCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'role')

class MaintenanceForm(forms.ModelForm):
    class Meta:
        model = MaintenanceLog
        fields = ['asset', 'service_date', 'description', 'cost']
        
        widgets = {
            'asset': forms.Select(attrs={'class': 'form-select border-secondary'}),
            'service_date': forms.DateInput(attrs={'type': 'date'}), 
            'description': forms.Textarea(attrs={'rows': 3}), 
            'cost': forms.NumberInput(attrs={'class': 'form-control border-secondary'}),
        }

    def __init__(self, *args, **kwargs):
        super(MaintenanceForm, self).__init__(*args, **kwargs)
        self.fields['asset'].empty_label = "Click to select..."
    
        if 'asset' in self.initial and self.initial['asset']:
            self.fields['asset'].disabled = True