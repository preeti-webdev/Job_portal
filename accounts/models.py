from django.contrib.auth.models import AbstractUser
from django.db import models

from django.conf import settings
class User(AbstractUser):

    USER_CHOICES = (
        ('jobseeker', 'Job Seeker'),
        ('employer', 'Employer'),
    )

    user_type = models.CharField(max_length=20, choices=USER_CHOICES)

    phone = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return self.username
    
class JobSeekerProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    bio = models.TextField(blank=True, null=True)

    skills = models.CharField(max_length=255)

    resume = models.FileField(upload_to='resumes/')

    def __str__(self):
        return self.user.username


class EmployerProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    company_name = models.CharField(max_length=255)

    company_description = models.TextField()

    website = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.company_name