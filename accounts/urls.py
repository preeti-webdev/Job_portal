from django.urls import path


from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views import (
    RegisterView,
    JobSeekerProfileView,
    EmployerProfileView,
    JobSeekerProfileDetailView,
    EmployerProfileDetailView
)
from .views import login_page, register_page

urlpatterns = [

    path('register/', RegisterView.as_view()),

    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),

    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('jobseeker/profile/',JobSeekerProfileView.as_view()),

    path('employer/profile/',EmployerProfileView.as_view() ),
    path('jobseeker/profile/detail/',JobSeekerProfileDetailView.as_view()),

    path('employer/profile/detail/',EmployerProfileDetailView.as_view()),
    path('login-page/', login_page),

    path('register-page/', register_page),
]



