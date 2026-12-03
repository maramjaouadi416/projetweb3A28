from django import forms
from .models import Appointment


class RdvForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["doctor", "appointment_date", "reason"]
        widgets = {
            "appointment_date": forms.DateTimeInput(
                attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"
            ),
        }


class RdvUpdateForm(RdvForm):
    class Meta(RdvForm.Meta):
        fields = ["appointment_date", "reason"]