from django.urls import path

from .views import DermatologyAppointmentListView, UpcomingAppointmentListView

app_name = "appointments"

urlpatterns = [
    path(
        "dermatology/",
        DermatologyAppointmentListView.as_view(),
        name="dermatology-appointments",
    ),
    path(
        "upcoming/",
        UpcomingAppointmentListView.as_view(),
        name="upcoming-appointments",
    ),
]
