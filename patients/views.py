from django.db.models import Max, Min
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Patient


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
