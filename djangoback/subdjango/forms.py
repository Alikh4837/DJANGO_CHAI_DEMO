from django import forms
from .models import chaivariety

class chaivarietyForm(forms.Form):
    chai_varity=forms.ModelChoiceField(queryset=chaivariety.objects.all(), label="Select Chai Variety")