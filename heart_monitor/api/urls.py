from django.urls import path
from .views import RegisterView, LoginView, AddPatientView, GetPatientsView, HeartRateView
urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("add_patients/", AddPatientView.as_view(), name="patients"),
    path("retrive/patient/", GetPatientsView.as_view(), name="retrive-patients"),
    path("patients/<int:patient_id>/heartrate/", HeartRateView.as_view(), name="heart-rate"),
]