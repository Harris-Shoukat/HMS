from rest_framework import serializers

from .models import Department, Doctor


class DepartmentDoctorCountSerializer(serializers.ModelSerializer):
    doctor_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Department
        fields = ("department_id", "name", "doctor_count")


class DepartmentSurgeryCountSerializer(serializers.ModelSerializer):
    surgery_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Department
        fields = ("department_id", "name", "surgery_count")


class HeadDoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ("doctor_id", "name", "specialization", "phone", "email")


class DepartmentHeadDoctorSerializer(serializers.ModelSerializer):
    head_doctor = HeadDoctorSerializer(read_only=True)

    class Meta:
        model = Department
        fields = ("department_id", "name", "head_doctor")
