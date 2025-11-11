from django import forms
from .models import TopupOrder

class TopupOrderForm(forms.ModelForm):
    class Meta:
        model = TopupOrder
        fields = ["game_uid", "amount", "payment_utr", "payment_screenshot"]
        widgets = {
            "game_uid": forms.TextInput(attrs={"placeholder": "Enter game UID"}),
            "amount": forms.NumberInput(attrs={"step": "0.01"}),
            "payment_utr": forms.TextInput(attrs={"placeholder": "Payment UTR / Transaction ID"}),
        }
