from django.db.models import Max, Min
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Patient


class PatientsWithAppointmentsWithoutSurgeryView(APIView):
    def get(self, request):
        appointment_patients = Patient.objects.filter(
            appointments__isnull=False
        ).values("patient_id", "name", "dob", "gender", "address", "phone", "email")
        surgery_patients = Patient.objects.filter(
            surgeries__isnull=False
        ).values("patient_id", "name", "dob", "gender", "address", "phone", "email")

        patients = appointment_patients.difference(surgery_patients).order_by(
            "patient_id"
        )
        return Response(list(patients))


class PatientsWithAppointmentPrescriptionAndSurgeryView(APIView):
    def get(self, request):
        appointment_patient_ids = Patient.objects.filter(
            appointments__isnull=False
        ).values_list("patient_id", flat=True)
        prescription_patient_ids = Patient.objects.filter(
            prescriptions__isnull=False
        ).values_list("patient_id", flat=True)
        surgery_patient_ids = Patient.objects.filter(
            surgeries__isnull=False
        ).values_list("patient_id", flat=True)

        patient_ids = appointment_patient_ids.intersection(
            prescription_patient_ids,
            surgery_patient_ids,
        )
        patients = (
            Patient.objects.filter(patient_id__in=patient_ids)
            .order_by("patient_id")
            .values("patient_id", "name", "dob", "gender", "address", "phone", "email")
        )
        return Response(list(patients))


class YoungestAndOldestPatientView(APIView):
    def get(self, request):
        extremes = Patient.objects.aggregate(
            youngest_dob=Max("dob"),
            oldest_dob=Min("dob"),
        )

        def patients_born_on(date):
            if date is None:
                return []
            return list(
                Patient.objects.filter(dob=date)
                .order_by("patient_id")
                .values("patient_id", "name", "dob")
            )

        return Response(
            {
                "youngest_patients": patients_born_on(extremes["youngest_dob"]),
                "oldest_patients": patients_born_on(extremes["oldest_dob"]),
            }
        )
