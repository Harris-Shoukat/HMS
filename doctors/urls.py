from django.urls import path

from .views import DepartmentDoctorCountListView, DepartmentHeadDoctorListView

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
]
