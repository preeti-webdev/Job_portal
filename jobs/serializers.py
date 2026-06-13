from rest_framework import serializers

from .models import Job
from .models import Job, JobApplication
from .models import (
    Job,
    JobApplication,
    SavedJob
)

class JobSerializer(serializers.ModelSerializer):

    class Meta:

        model = Job

        fields = '__all__'

        read_only_fields = ['employer']

class JobApplicationSerializer(serializers.ModelSerializer):

    class Meta:

        model = JobApplication

        fields = '__all__'

        read_only_fields = ['applicant']

class SavedJobSerializer(serializers.ModelSerializer):

    class Meta:

        model = SavedJob

        fields = '__all__'

        read_only_fields = ['user']
