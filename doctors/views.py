from django.db.models import Count
from rest_framework import generics

from .models import Department
from .serializers import DepartmentDoctorCountSerializer


class DepartmentDoctorCountListView(generics.ListAPIView):
    serializer_class = DepartmentDoctorCountSerializer

    def get_queryset(self):
        return (
            Department.objects.annotate(doctor_count=Count("doctors"))
            .order_by("-doctor_count", "department_id")
        )
