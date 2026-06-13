

# Register your models here.
from django.contrib import admin

from .models import Job, JobApplication
from .models import Job, SavedJob


admin.site.register(Job)
admin.site.register(JobApplication)
admin.site.register(SavedJob)


from .models import (
    Job,
    JobApplication,
    SavedJob
)



