from datetime import datetime, timedelta, timezone as datetime_timezone
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse

from appointments.models import Appointment
from doctors.models import Department, Doctor
from patients.models import Patient


class UpcomingAppointmentListViewTests(TestCase):
    def setUp(self):
        self.now = datetime(2026, 1, 1, 12, tzinfo=datetime_timezone.utc)
        self.time_patch = patch("appointments.views.timezone.now", return_value=self.now)
        self.time_patch.start()
        self.addCleanup(self.time_patch.stop)

        department = Department.objects.create(name="Test Department")
        doctor = Doctor.objects.create(
            name="Test Doctor",
            specialization="General",
            phone="555-0100",
            email="doctor@example.com",
            department=department,
        )
        patient = Patient.objects.create(
            name="Test Patient",
            dob=datetime(1990, 1, 1).date(),
            gender=Patient.Gender.OTHER,
            address="Test address",
            phone="555-0101",
            email="patient@example.com",
        )

        self.appointments = {
            "inside": Appointment.objects.create(
                patient=patient,
                doctor=doctor,
                appointment_date=self.now + timedelta(days=5),
            ),
            "boundary": Appointment.objects.create(
                patient=patient,
                doctor=doctor,
                appointment_date=self.now + timedelta(days=30),
            ),
            "outside": Appointment.objects.create(
                patient=patient,
                doctor=doctor,
                appointment_date=self.now + timedelta(days=31),
            ),
            "past": Appointment.objects.create(
                patient=patient,
                doctor=doctor,
                appointment_date=self.now - timedelta(seconds=1),
            ),
            "cancelled": Appointment.objects.create(
                patient=patient,
                doctor=doctor,
                appointment_date=self.now + timedelta(days=2),
                status=Appointment.Status.CANCELLED,
            ),
        }

    def test_lists_scheduled_appointments_in_next_30_days_in_date_order(self):
        response = self.client.get(reverse("appointments:upcoming-appointments"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [item["appointment_id"] for item in response.json()],
            [
                self.appointments["inside"].appointment_id,
                self.appointments["boundary"].appointment_id,
            ],
        )
