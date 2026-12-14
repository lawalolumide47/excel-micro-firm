from django import forms
from .models import Enquiry


class ContactForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput)

    class Meta:
        model = Enquiry
        fields = ["name", "email", "phone", "category", "message", "consent"]
        widgets = {
            "message": forms.Textarea(attrs={"rows": 5}),
            "phone": forms.TextInput(attrs={"placeholder": "Optional"}),
        }

    def clean_website(self):
        if self.cleaned_data.get("website"):
            raise forms.ValidationError("Spam detected.")
        return ""

    def clean_consent(self):
        if not self.cleaned_data.get("consent"):
            raise forms.ValidationError("Please accept the privacy notice to continue.")
        return True