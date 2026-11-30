from django.urls import path

from .views import (
    PatientsWithAppointmentsWithoutSurgeryView,
    YoungestAndOldestPatientView,
)

app_name = "patients"

urlpatterns = [
    path(
        "with-appointments-without-surgery/",
        PatientsWithAppointmentsWithoutSurgeryView.as_view(),
        name="appointments-without-surgery",
    ),
    path(
        "youngest-oldest/",
        YoungestAndOldestPatientView.as_view(),
        name="youngest-oldest",
    ),
]
