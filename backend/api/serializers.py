from rest_framework import serializers
from .models import Resume, JobDescription

class ResumeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = '__all__'

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobDescription
        fields = '__all__'
