from django import forms
from departments.models import Department
from .models import Student


class StudentSearchForm(forms.Form):
    search = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "class": "rounded-lg border p-2",
            "placeholder": "Search student..."
        })
    )

    department = forms.ModelChoiceField(
        queryset=Department.objects.all(),
        required=False,
        empty_label="All Departments",
        widget=forms.Select(attrs={
            "class": "rounded-lg border p-2"
        })
    )

    status = forms.ChoiceField(
        choices=[
            ("", "All Status"),
            ("active", "Active"),
            ("inactive", "Inactive"),
        ],
        required=False,
        widget=forms.Select(attrs={
            "class": "rounded-lg border p-2"
        })
    )


class StudentForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                "class": "w-full rounded-lg border border-gray-400 bg-white px-3 py-2 text-gray-800 focus:border-indigo-500 focus:outline-none focus:ring-2 focus:ring-indigo-200"
            })

    class Meta:
        model = Student
        fields = [
            "full_name",
            "email",
            "roll_number",
            "department",
            "date_of_birth",
            "phone",
            "profile_image",
            "is_active",
        ]

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()

        if Student.objects.filter(email__iexact=email).exclude(
            pk=self.instance.pk
        ).exists():
            raise forms.ValidationError(
                "This email is already registered."
            )

        return email

    def clean_date_of_birth(self):
        dob = self.cleaned_data["date_of_birth"]

        from datetime import date

        if dob >= date.today():
            raise forms.ValidationError(
                "Date of birth must be in the past."
            )

        return dob

    def clean_phone(self):
        phone = self.cleaned_data.get("phone", "").strip()

        if phone and not phone.isdigit():
            raise forms.ValidationError(
                "Phone number must contain digits only."
            )

        if phone and len(phone) < 7:
            raise forms.ValidationError(
                "Phone number must be at least 7 digits."
            )

        return phone