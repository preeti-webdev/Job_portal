from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import RetrieveUpdateAPIView

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import (
    login,
    logout,
    authenticate
)
from django.contrib.auth.decorators import login_required

from .models import (
    JobSeekerProfile,
    EmployerProfile
)

from .serializers import (
    RegisterSerializer,
    JobSeekerProfileSerializer,
    EmployerProfileSerializer
)

from .forms import (
    RegisterForm,
    LoginForm,
    UpdateProfileForm
)


class RegisterView(APIView):

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    'message': 'User registered successfully',
                    'data': serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class JobSeekerProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        data = request.data.copy()

        data['user'] = request.user.id

        serializer = JobSeekerProfileSerializer(data=data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)


class EmployerProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        data = request.data.copy()

        data['user'] = request.user.id

        serializer = EmployerProfileSerializer(data=data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)


class JobSeekerProfileDetailView(RetrieveUpdateAPIView):

    serializer_class = JobSeekerProfileSerializer

    permission_classes = [IsAuthenticated]

    def get_object(self):

        return JobSeekerProfile.objects.get(
            user=self.request.user
        )


class EmployerProfileDetailView(RetrieveUpdateAPIView):

    serializer_class = EmployerProfileSerializer

    permission_classes = [IsAuthenticated]

    def get_object(self):

        return EmployerProfile.objects.get(
            user=self.request.user
        )


def register_page(request):

    form = RegisterForm()

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            messages.success(
                request,
                'Registration successful'
            )

            login(request, user)

            return redirect('/')

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


def login_page(request):

    form = LoginForm()

    if request.method == 'POST':

        form = LoginForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            username = form.cleaned_data.get(
                'username'
            )

            password = form.cleaned_data.get(
                'password'
            )

            user = authenticate(
                username=username,
                password=password
            )

            if user is not None:

                messages.success(
                    request,
                    'Login successful'
                )

                login(request, user)

                return redirect('/')

    return render(
        request,
        'accounts/login.html',
        {'form': form}
    )


def logout_page(request):

    logout(request)

    return redirect('/')


def profile_page(request):

    return render(
        request,
        'accounts/profile.html'
    )


@login_required
def update_profile_page(request):

    form = UpdateProfileForm(
        instance=request.user
    )

    if request.method == 'POST':

        form = UpdateProfileForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Profile updated'
            )

            return redirect('/profile/')

    return render(
        request,
        'accounts/update_profile.html',
        {'form': form}
    )