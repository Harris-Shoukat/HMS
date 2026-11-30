from django.urls import path

from .views import (
    PatientsWithAppointmentPrescriptionAndSurgeryView,
    PatientsWithAppointmentsWithoutSurgeryView,
    YoungestAndOldestPatientView,
)

app_name = "patients"

urlpatterns = [
    path(
        "with-appointment-prescription-and-surgery/",
        PatientsWithAppointmentPrescriptionAndSurgeryView.as_view(),
        name="appointment-prescription-and-surgery",
    ),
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
