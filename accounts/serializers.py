from rest_framework import serializers
from .models import User
from .models import JobSeekerProfile, EmployerProfile

class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'password',
            'user_type',
            'phone'
        ]

    def create(self, validated_data):

        password = validated_data.pop('password')

        user = User(**validated_data)

        user.set_password(password)

        user.save()

        return user
    
class JobSeekerProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = JobSeekerProfile

        fields = '__all__'
        
class EmployerProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployerProfile

        fields = '__all__'