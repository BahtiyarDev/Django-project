from django.forms import ModelForm
from .models import Item
from django import forms


class ItemForm(ModelForm):
    class Meta:
        model = Item
        fields = ['item_title', 'item_dscr',
                'item_price', 'item_img', 'item_halal']

        widgets = {
                    'item_title': forms.TextInput(attrs={'class': 'form-control'}),
                    'item_dscr': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
                    'item_price': forms.NumberInput(attrs={'class': 'form-control'}),
                    'item_img': forms.TextInput(attrs={'class': 'form-control'}),
                    'item_halal': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
                }   

