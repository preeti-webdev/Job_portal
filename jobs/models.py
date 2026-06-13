from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings
from accounts.models import JobSeekerProfile

class Job(models.Model):

    employer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=255)

    description = models.TextField()

    skills_required = models.CharField(max_length=255)

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    location = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class JobApplication(models.Model):

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    applicant = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    resume = models.FileField(
        upload_to='applications/resumes/'
    )

    cover_letter = models.TextField()

    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:

        unique_together = ['job', 'applicant']

    def __str__(self):

        return f"{self.applicant.username} applied to {self.job.title}"
    
class SavedJob(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE
    )

    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:

        unique_together = ['user', 'job']

    def __str__(self):

        return f"{self.user.username} saved {self.job.title}"
    
STATUS_CHOICES = (
    ('pending', 'Pending'),
    ('shortlisted', 'Shortlisted'),
    ('rejected', 'Rejected'),
)

status = models.CharField(
    max_length=20,
    choices=STATUS_CHOICES,
    default='pending'
)

applied_at = models.DateTimeField(auto_now_add=True)