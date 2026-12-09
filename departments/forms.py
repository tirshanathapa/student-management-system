from django import forms
from .models import Department


class DepartmentForm(forms.ModelForm):

    def clean_name(self):
        name = self.cleaned_data["name"].strip()

        if Department.objects.filter(name__iexact=name).exists():
            raise forms.ValidationError(
                "This department name already exists."
            )

        return name

    def clean_code(self):
        code = self.cleaned_data["code"].strip()

        if Department.objects.filter(code__iexact=code).exists():
            raise forms.ValidationError(
                "This department code already exists."
            )

        return code
    class Meta:
        model = Department
        fields = ["name", "code", "description"]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "w-full rounded-lg border p-2",
                "placeholder": "Enter department name"
            }),
            "code": forms.TextInput(attrs={
                "class": "w-full rounded-lg border p-2",
                "placeholder": "Enter department code"
            }),
            "description": forms.Textarea(attrs={
                "class": "w-full rounded-lg border p-2",
                "placeholder": "Enter description",
                "rows": 3
            }),
        }