from django import forms
from restapi.models import (
    Department,
    BdLine,
    BdMachine,
    SparePart,
    SubEquipment,
    BreakdownSlip
)


class BdslipForm(forms.Form):
    """Form to create Breakdown slip."""

    line_name = forms.ChoiceField(
        choices=[
            ("", "Select Line"),
        ],
        label="Line Name",
        required=True
    )
    machine_name = forms.ChoiceField(
        choices=[
            ("", "Select Machine"),
        ],
        label="Machine Name",
        required=True
    )
    shift = forms.ChoiceField(
        choices=[
            ("", "Select Shift"),
            ("first_shift", "1st Shift"),
            ("second_shift", "2nd Shift"),
            ("third_shift", "3rd Shift"),
        ],
        label="Select Shift",
        required=True
    )
    start_date = forms.DateTimeField(label="Start Date", required=True)
    end_date = forms.DateTimeField(label="End Date", required=True)
    received_date = forms.DateTimeField(label="Received Date", required=True)
    total_time = forms.CharField(max_length=200, required=True)

    problem_description = forms.CharField(
        widget=forms.Textarea(attrs={'placeholder': 'Add Problem Description'}),
        required=True)
    notes = forms.CharField(
        widget=forms.Textarea(attrs={'placeholder': 'Add your Notes/Soutions here'}),
        required=True
    )
    micro_categ_level_1 = forms.ChoiceField(
        choices=[
            ("", "Select"),
        ],
        label="Level 1",
        required=False
    )
    micro_categ_level_2 = forms.ChoiceField(
        choices=[
            ("", "Select")
        ],
        label="Level 2",
        required=False
    )
    used_spare_part = forms.ChoiceField(
        choices=[
            ("", "Select Spare"),
        ],
        label="Used Spare Part",
        required=False
    )
    reqd_spare_part = forms.ChoiceField(
        choices=[
            ("", "Select Spare"),
        ],
        label="Required Spare Part",
        required=False
    )
    operator_emp_code = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Operator Emp code'}),
        max_length=100,
        required=False)
    operator_name = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Operator Name'}),
        max_length=100,
        required=True
    )
    operator_dept = forms.ChoiceField(
        choices=[
            ("", "Select Department"),
        ],
        required=True
    )

    maintenance_emp_code = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Maintenance Emp code'}),
        max_length=100,
        required=False
    )
    maintenance_name = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Maintenance Name'}),
        max_length=100,
        required=True
    )
    maintenance_dept = forms.ChoiceField(
        choices=[
            ("", "Select Department"),
        ],
        required=True,
    )


class BdslipAdminForm(forms.ModelForm):
    """Form to create Breakdown slip from admin."""

    class Meta:
        model = BreakdownSlip
        fields = [
            'line_name', 'machine_name','shift',
            'start_date','end_date','received_date','total_time',
            'problem_description','notes',
            'micro_categ_level_1','micro_categ_level_2',
            'used_spare_part','required_spare_part',
            'operator_emp_code', 'operator_name','operator_dept',
            'maintenance_emp_code', 'maintenance_name','maintenance_dept'
        ]
    
    def __init__(self,*args, **kwargs):
        super(BdslipAdminForm, self).__init__(*args, **kwargs)

    line_name = forms.ChoiceField(
        choices=[
            ("", "Select Line"),
        ],
        label="Line Name",
        required=True
    )
    machine_name = forms.ChoiceField(
        choices=[
            ("", "Select Machine"),
        ],
        label="Machine Name",
        required=True
    )
    shift = forms.ChoiceField(
        choices=[
            ("", "Select Shift"),
            ("first_shift", "1st Shift"),
            ("second_shift", "2nd Shift"),
            ("third_shift", "3rd Shift"),
        ],
        label="Select Shift",
        required=True
    )
    start_date = forms.DateTimeField(
        label="Start Date",
        # widget=forms.widgets.DateInput(attrs={'type': 'date'}),
        required=True
        )
    end_date = forms.DateTimeField(label="End Date", required=True)
    received_date = forms.DateTimeField(label="Received Date", required=True)
    total_time = forms.CharField(max_length=200, required=True)

    problem_description = forms.CharField(
        widget=forms.Textarea(attrs={'placeholder': 'Add Problem Description'}),
        required=True)
    notes = forms.CharField(
        widget=forms.Textarea(attrs={'placeholder': 'Add your Notes/Soutions here'}),
        required=True
    )
    micro_categ_level_1 = forms.ChoiceField(
        choices=[
            ("", "Select"),
        ],
        label="Level 1",
        required=False
    )
    micro_categ_level_2 = forms.ChoiceField(
        choices=[
            ("", "Select")
        ],
        label="Level 2",
        required=False
    )
    used_spare_part = forms.ChoiceField(
        choices=[
            ("", "Select Spare"),
        ],
        label="Used Spare Part",
        required=False
    )
    required_spare_part = forms.ChoiceField(
        choices=[
            ("", "Select Spare"),
        ],
        label="Required Spare Part",
        required=False
    )
    operator_emp_code = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Operator Emp code'}),
        max_length=100,
        required=False)
    operator_name = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Operator Name'}),
        max_length=100,
        required=True
    )
    operator_dept = forms.ChoiceField(
        choices=[
            ("", "Select Department"),
        ],
        required=True
    )

    maintenance_emp_code = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Maintenance Emp code'}),
        max_length=100,
        required=False
    )
    maintenance_name = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Maintenance Name'}),
        max_length=100,
        required=True
    )
    maintenance_dept = forms.ChoiceField(
        choices=[
            ("", "Select Department"),
        ],
        required=True,
    )
