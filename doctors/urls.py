from django.urls import path

from .views import DepartmentDoctorCountListView

app_name = "doctors"

urlpatterns = [
    path(
        "department-counts/",
        DepartmentDoctorCountListView.as_view(),
        name="department-counts",
    ),
]
