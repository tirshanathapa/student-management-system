from django import forms
from .models import Course
from .models import Enrollment

class CourseForm(forms.ModelForm):

    def clean_credit_hours(self):
        credit_hours = self.cleaned_data.get("credit_hours")

        if credit_hours < 1 or credit_hours > 6:
            raise forms.ValidationError(
                "Credit hours must be between 1 and 6."
            )

        return credit_hours

    class Meta:
        model = Course
        fields = [
            "title",
            "code",
            "department",
            "description",
            "credit_hours",
        ]

        widgets = {
            "title": forms.TextInput(attrs={
                "class": "w-full border rounded-lg p-2"
            }),
            "code": forms.TextInput(attrs={
                "class": "w-full border rounded-lg p-2"
            }),
            "department": forms.Select(attrs={
                "class": "w-full border rounded-lg p-2"
            }),
            "description": forms.Textarea(attrs={
                "class": "w-full border rounded-lg p-2",
                "rows": 4
            }),
            "credit_hours": forms.NumberInput(attrs={
                "class": "w-full border rounded-lg p-2",
                "min": 1,
                "max": 6
            }),
        }

    

class EnrollmentForm(forms.ModelForm):

    class Meta:
        model = Enrollment
        fields = [
            "student",
            "course",
            "status",
        ]

        widgets = {
            "student": forms.Select(attrs={
                "class": "w-full border rounded-lg p-2"
            }),
            "course": forms.Select(attrs={
                "class": "w-full border rounded-lg p-2"
            }),
            "status": forms.Select(attrs={
                "class": "w-full border rounded-lg p-2"
            }),
        }