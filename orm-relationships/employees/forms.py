from django import forms
from .models import Employee


class EmployeeForm(forms.ModelForm):

    class Meta:
        model = Employee

        fields = [
            "first_name",
            "last_name",
            "email",
            "department",
            "salary",
            "date_joined",
        ]

        widgets = {
            "first_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter first name",
                }
            ),

            "last_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter last name",
                }
            ),

            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter email address",
                }
            ),

            "department": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter department",
                }
            ),

            "salary": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "placeholder": "Enter salary",
                }
            ),

            "date_joined": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date",
                },
                format="%Y-%m-%d",
            ),
        }
        
        from django import forms
from .models import Department


class EmployeeSearchForm(forms.Form):

    name = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Search by first or last name"
        })
    )

    department = forms.ModelChoiceField(
        queryset=Department.objects.all().order_by("name"),
        required=False,
        empty_label="All departments",
        widget=forms.Select(attrs={
            "class": "form-select"
        })
    )

    min_salary = forms.DecimalField(
        required=False,
        min_value=0,
        widget=forms.NumberInput(attrs={
            "class": "form-control",
            "placeholder": "Minimum salary",
            "step": "0.01"
        })
    )

    max_salary = forms.DecimalField(
        required=False,
        min_value=0,
        widget=forms.NumberInput(attrs={
            "class": "form-control",
            "placeholder": "Maximum salary",
            "step": "0.01"
        })
    )

    def clean(self):
        cleaned_data = super().clean()

        min_salary = cleaned_data.get("min_salary")
        max_salary = cleaned_data.get("max_salary")

        if (
            min_salary is not None
            and max_salary is not None
            and min_salary > max_salary
        ):
            raise forms.ValidationError(
                "Minimum salary cannot exceed maximum salary."
            )

        return cleaned_data