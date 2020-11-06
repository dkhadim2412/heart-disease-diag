from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from accounts.models import *

def accueil(request):
    doctor = False
    user = request.user
    try:
        userDoc = Doctor.objects.get(user=user)
        doctor = True
    except Doctor.DoesNotExist:
        doctor = False
    dataset = Dataset.objects.all()
    context = {
        'dataset':dataset,
        'doctor':doctor
    }
    return render(request,'diagnostic/home.html',context)

def patients(request):
    doctor = False
    user = request.user
    try:
        userDoc = Doctor.objects.get(user=user)
        doctor = True
    except Doctor.DoesNotExist:
        doctor = False
    patients = Patient.objects.all()
    if request.method == "POST":
        username_patient = request.POST['patient']
        message = request.POST['message']
        user_patient = User.objects.get(username=username_patient)
        patient = Patient.objects.get(user=user_patient) 
        user_doctor = request.user
        doctor = Doctor.objects.get(user=user_doctor)

        feedback = FeedBack()
        feedback.doctor = doctor
        feedback.patient = patient
        feedback.content = message

        feedback.save()

    context = {
        'doctor':doctor,
        'patients':patients
    }
    return render(request,'diagnostic/patients.html',context)


def mydoctors(request):
    doctor = False
    user = request.user
    try:
        userDoc = Doctor.objects.get(user=user)
        doctor = True
    except Doctor.DoesNotExist:
        doctor = False

    doctors = Doctor.objects.all()

    context = {
        'doctors':doctors,
        'doctor':doctor
    }

    return render(request, 'diagnostic/doctors.html',context)


def myfeedbacks(request):
    doctor = False
    user = request.user
    try:
        userDoc = Doctor.objects.get(user=user)
        doctor = True
    except Doctor.DoesNotExist:
        doctor = False

    feedbacks = FeedBack.objects.filter(doctor=userDoc)

    context = {
        'feedbacks':feedbacks,
        'doctor':doctor
    }

    return render(request, 'diagnostic/feedbacks.html',context)


def myfeedbacksPatient(request):
    doctor = False
    user = request.user
    try:
        userDoc = Doctor.objects.get(user=user)
        doctor = True
    except Doctor.DoesNotExist:
        doctor = False

    patient = Patient.objects.get(user=user)

    feedbacks = FeedBack.objects.filter(patient=patient)

    context = {
        'feedbacks':feedbacks,
        'doctor':doctor
    }

    return render(request, 'diagnostic/feedbacks_patient.html',context)