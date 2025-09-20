from rest_framework import serializers
from .models import User, Patient, HeartRateRecord

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','email', 'password']

class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ['id', 'first_name', 'last_name', 'date_of_birth', 'gender', 'contact_number', 'created_at']
        read_only_fields = ['user']

class HeartRateRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeartRateRecord
        fields = ['patient', 'heart_rate', 'timestamp']



