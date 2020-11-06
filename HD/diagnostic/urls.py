from django.contrib import admin
from django.urls import path
from diagnostic import views

urlpatterns = [
    path('home', views.accueil, name="accueil"),
    path('patients', views.patients,name="patients"),
    path('docteurs',views.mydoctors,name="doctors"),
    path('feedbacks',views.myfeedbacks, name="feedbacks"),
    path('feedbacks_', views.myfeedbacksPatient, name="feedbacksP")
]