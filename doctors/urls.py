from django.urls import path

from .views import (
    DepartmentDoctorCountListView,
    DepartmentHeadDoctorListView,
    DepartmentSurgeryCountListView,
)

app_name = "doctors"

urlpatterns = [
    path(
        "department-heads/",
        DepartmentHeadDoctorListView.as_view(),
        name="department-heads",
    ),
    path(
        "department-counts/",
        DepartmentDoctorCountListView.as_view(),
        name="department-counts",
    ),
    path(
        "department-surgery-counts/",
        DepartmentSurgeryCountListView.as_view(),
        name="department-surgery-counts",
    ),
]
