from django.forms import ModelForm
from .models import *

class LogForm(ModelForm):
    class Meta:
        model = Log
        fields = '__all__'

class TechForm(ModelForm):
    class Meta:
        model = Technical
        fields = '__all__'
