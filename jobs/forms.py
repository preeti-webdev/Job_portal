from django import forms

from .models import (
    Job,
    JobApplication
)


class JobForm(forms.ModelForm):

    class Meta:

        model = Job

        fields = [
            'title',
            'description',
            'skills_required',
            'salary',
            'location'
        ]


class JobApplicationForm(forms.ModelForm):

    class Meta:

        model = JobApplication

        fields = [
            'resume',
            'cover_letter'
        ]

