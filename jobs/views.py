
from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics, filters
from rest_framework.permissions import IsAuthenticated


from .models import Job, JobApplication, SavedJob


from .serializers import (
    JobSerializer,
    JobApplicationSerializer,
    SavedJobSerializer
)

from accounts.models import User

from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required

from .forms import (
    JobForm,
    JobApplicationForm
)
# DRF REST API VIEWS
class JobCreateListView(generics.ListCreateAPIView):

    serializer_class = JobSerializer

    permission_classes = [IsAuthenticated]

    queryset = Job.objects.all().order_by('-created_at')

    def perform_create(self, serializer):

        serializer.save(
            employer=self.request.user
        )


class JobDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = JobSerializer

    permission_classes = [IsAuthenticated]

    queryset = Job.objects.all()



class JobCreateListView(generics.ListCreateAPIView):

    serializer_class = JobSerializer

    permission_classes = [IsAuthenticated]

    queryset = Job.objects.all().order_by('-created_at')

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        'location',
    ]

    search_fields = [
        'title',
        'skills_required',
        'location',
    ]

    ordering_fields = [
        'salary',
        'created_at',
    ]

    def perform_create(self, serializer):

        serializer.save(
            employer=self.request.user
        )

class JobApplyView(generics.CreateAPIView):

    serializer_class = JobApplicationSerializer

    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):

        serializer.save(
            applicant=self.request.user
        )
        
class EmployerApplicationsView(generics.ListAPIView):

    serializer_class = JobApplicationSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return JobApplication.objects.filter(
            job__employer=self.request.user
        ).order_by('-applied_at')
    
class SaveJobView(generics.CreateAPIView):

    serializer_class = SavedJobSerializer

    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):

        serializer.save(user=self.request.user)

class SavedJobsListView(generics.ListAPIView):

    serializer_class = SavedJobSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return SavedJob.objects.filter(
            user=self.request.user
        ).order_by('-saved_at')
    
class ApplicationStatusUpdateView(
    generics.UpdateAPIView
):

    serializer_class = JobApplicationSerializer

    permission_classes = [IsAuthenticated]

    queryset = JobApplication.objects.all()


from django.shortcuts import render, get_object_or_404

from .models import Job



# DJANGO TEMPLATE VIEWS (HTML)

def home(request):

    return render(request, 'home.html')


def job_list(request):

    jobs = Job.objects.all().order_by('-created_at')

    keyword = request.GET.get('keyword')

    location = request.GET.get('location')

    if keyword:

        jobs = jobs.filter(
            title__icontains=keyword
        )

    if location:

        jobs = jobs.filter(
            location__icontains=location
        )

    return render(
        request,
        'jobs/job_list.html',
        {'jobs': jobs}
    )


def job_detail(request, pk):

    job = get_object_or_404(Job, id=pk)

    return render(
        request,
        'jobs/job_detail.html',
        {'job': job}
    )



@login_required
def create_job(request):

    if request.user.user_type != 'employer':

        return redirect('/')

    form = JobForm()

    if request.method == 'POST':

        form = JobForm(request.POST)

        if form.is_valid():

            job = form.save(commit=False)

            job.employer = request.user

            job.save()
            

            return redirect('/jobs/')
        

    return render(
        request,
        'jobs/create_job.html',
        {'form': form}
    )



@login_required
def apply_job(request, pk):

    if request.user.user_type != 'jobseeker':

        return redirect('/')

    job = get_object_or_404(
        Job,
        id=pk
    )

    form = JobApplicationForm()

    if request.method == 'POST':

        form = JobApplicationForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            application = form.save(
                commit=False
            )

            application.job = job

            application.applicant = request.user

            application.save()

            return redirect('/jobs/')

    return render(request,'jobs/apply_job.html',{'form': form,'job': job}
    )


@login_required
def employer_dashboard(request):

    jobs = Job.objects.filter(
        employer=request.user
    )

    total_jobs = jobs.count()

    total_applications = 0

    for job in jobs:

        total_applications += (
            job.applications.count()
        )

    return render(
        request,
        'jobs/employer_dashboard.html',
        {
            'total_jobs': total_jobs,
            'total_applications': total_applications
        }
    )
@login_required
def my_jobs(request):

    jobs = Job.objects.filter(
        employer=request.user
    ).order_by('-created_at')

    return render(
        request,
        'jobs/my_jobs.html',
        {'jobs': jobs}
    )
@login_required
def edit_job(request, pk):

    job = get_object_or_404(
        Job,
        id=pk,
        employer=request.user
    )

    form = JobForm(instance=job)

    if request.method == 'POST':

        form = JobForm(
            request.POST,
            instance=job
        )

        if form.is_valid():

            form.save()

            return redirect('/jobs/my-jobs/')

    return render(
        request,
        'jobs/create_job.html',
        {'form': form}
    )

@login_required
def delete_job(request, pk):

    job = get_object_or_404(
        Job,
        id=pk,
        employer=request.user
    )

    job.delete()

    return redirect('/jobs/my-jobs/')


@login_required
def applicant_list(request, pk):

    job = get_object_or_404(
        Job,
        id=pk,
        employer=request.user
    )

    applications = job.applications.all()

    return render(
        request,
        'jobs/applicant_list.html',
        {
            'job': job,
            'applications': applications
        }
    )

@login_required
def update_status(request, pk, status):

    application = get_object_or_404(
        JobApplication,
        id=pk
    )

    application.status = status

    application.save()

    return redirect(
        f'/jobs/applicants/{application.job.id}/'
    )



@login_required
def save_job(request, pk):

    job = get_object_or_404(
        Job,
        id=pk
    )

    SavedJob.objects.get_or_create(
        user=request.user,
        job=job
    )

    return redirect('/jobs/')

@login_required
def saved_jobs(request):

    saved_jobs = SavedJob.objects.filter(
        user=request.user
    ).order_by('-saved_at')

    return render(
        request,
        'jobs/saved_jobs.html',
        {'saved_jobs': saved_jobs}
    )

@login_required
def applied_jobs(request):

    applications = JobApplication.objects.filter(
        applicant=request.user
    ).order_by('-applied_at')

    return render(
        request,
        'jobs/applied_jobs.html',
        {'applications': applications}
    )

@login_required
def user_dashboard(request):

    total_applied = JobApplication.objects.filter(
        applicant=request.user
    ).count()

    total_saved = SavedJob.objects.filter(
        user=request.user
    ).count()

    return render(
        request,
        'jobs/user_dashboard.html',
        {
            'total_applied': total_applied,
            'total_saved': total_saved
        }
    )
@login_required
def admin_dashboard(request):

    if not request.user.is_superuser:

        return redirect('/')

    total_users = User.objects.count()

    total_jobs = Job.objects.count()

    total_applications = (
        JobApplication.objects.count()
    )

    return render(
        request,
        'jobs/admin_dashboard.html',
        {
            'total_users': total_users,
            'total_jobs': total_jobs,
            'total_applications': total_applications
        }
    )