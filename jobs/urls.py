from django.urls import path

from .views import (
    JobCreateListView,
    JobDetailView,
    JobApplyView,
    EmployerApplicationsView,
    SaveJobView,
    SavedJobsListView,
    ApplicationStatusUpdateView
)

urlpatterns = [

    path('',JobCreateListView.as_view()),

    path('<int:pk>/',JobDetailView.as_view() ),
    path('apply/',JobApplyView.as_view()),

    path('applications/',EmployerApplicationsView.as_view()),
    path('save/',SaveJobView.as_view()),

    path('saved/',SavedJobsListView.as_view()),
    path('application-status/<int:pk>/',ApplicationStatusUpdateView.as_view()),

]



from .views import (
    job_list,
    job_detail,
    create_job,
    apply_job,
    employer_dashboard,
    my_jobs,
    edit_job,
    delete_job,
    applicant_list,
    update_status,
    save_job,
    saved_jobs,
    applied_jobs,
    user_dashboard,
    admin_dashboard
)


urlpatterns = [

    path(
        '',
        job_list,
        name='job_list'
    ),

    path(
        'create/',
        create_job,
        name='create_job'
    ),

    path(
        'my-jobs/',
        my_jobs,
        name='my_jobs'
    ),

    path(
        'edit/<int:pk>/',
        edit_job,
        name='edit_job'
    ),

    path(
        'delete/<int:pk>/',
        delete_job,
        name='delete_job'
    ),

    path(
        'applicants/<int:pk>/',
        applicant_list,
        name='applicant_list'
    ),

    path(
        'status/<int:pk>/<str:status>/',
        update_status,
        name='update_status'
    ),

    path(
        '<int:pk>/',
        job_detail,
        name='job_detail'
    ),

    path(
        'apply/<int:pk>/',
        apply_job,
        name='apply_job'
    ),

    path(
        'dashboard/',
        employer_dashboard,
        name='dashboard'
    ),

    path(
    'save/<int:pk>/',
    save_job,
    name='save_job'
    ),

    path(
    'saved-jobs/',
    saved_jobs,
    name='saved_jobs'
    ),

    path(
    'applied-jobs/',
    applied_jobs,
    name='applied_jobs'
    ),

    path(
    'user-dashboard/',
    user_dashboard,
    name='user_dashboard'
    ),
    path(
    'admin-dashboard/',
    admin_dashboard,
    name='admin_dashboard'
),
]



