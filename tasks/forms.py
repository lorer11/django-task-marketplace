from django import forms
from .models import Bid, ServiceTask

class BidForm(forms.ModelForm):
    class Meta:
        model = Bid
        fields = ['offered_price', 'message']

class Create(forms.ModelForm):
    class Meta:
        model = ServiceTask
        fields = ['category', 'budget', 'description', 'title']