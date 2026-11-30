from django.test import TestCase
from django.urls import reverse

from patients.models import Patient


class YoungestAndOldestPatientViewTests(TestCase):
    def create_patient(self, name, dob):
        return Patient.objects.create(
            name=name,
            dob=dob,
            gender=Patient.Gender.OTHER,
            address="Test address",
            phone="555-0100",
            email=f"{name.lower().replace(' ', '.')}@example.com",
        )

    def test_returns_all_patients_with_youngest_and_oldest_birth_dates(self):
        oldest = self.create_patient("Oldest Patient", "1940-01-01")
        self.create_patient("Middle Patient", "1980-01-01")
        youngest = self.create_patient("Youngest Patient", "2010-01-01")
        youngest_tie = self.create_patient("Youngest Tie", "2010-01-01")

        response = self.client.get(reverse("patients:youngest-oldest"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [patient["patient_id"] for patient in response.json()["youngest_patients"]],
            [youngest.patient_id, youngest_tie.patient_id],
        )
        self.assertEqual(
            [patient["patient_id"] for patient in response.json()["oldest_patients"]],
            [oldest.patient_id],
        )

    def test_returns_empty_lists_when_there_are_no_patients(self):
        response = self.client.get(reverse("patients:youngest-oldest"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"youngest_patients": [], "oldest_patients": []},
        )
