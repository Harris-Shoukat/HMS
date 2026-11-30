from django.urls import path

from .views import YoungestAndOldestPatientView

app_name = "patients"

urlpatterns = [
    path(
        "youngest-oldest/",
        YoungestAndOldestPatientView.as_view(),
        name="youngest-oldest",
    ),
]
