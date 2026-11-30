from rest_framework import serializers

from .models import Department


class DepartmentDoctorCountSerializer(serializers.ModelSerializer):
    doctor_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Department
        fields = ("department_id", "name", "doctor_count")
