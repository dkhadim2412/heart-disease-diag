from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth import login, logout, authenticate
from diagnostic.heart_model import prediction_model

def home(request):
    diagnostic = False
    context = {}
    if request.method == "POST":
        firstName = request.POST['firstName']
        lastName = request.POST['lastName']
        age = request.POST['age']
        sex = request.POST['sexe']
        cp = request.POST['cp']
        trestbps = request.POST['trestbps']
        chol = request.POST['chol']
        fbs = request.POST['fbs']
        restecg = request.POST['restecg']
        thalach = request.POST['thalach']
        exang = request.POST['exang']
        oldpeak = request.POST['oldpeak']
        slope = request.POST['slope']
        ca = request.POST['ca']
        thal = request.POST['thal']

        X = [[age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal]]
        result = prediction_model(X)

        sample = Dataset()
        sample.firstName = firstName
        sample.lastName = lastName
        sample.age = age
        sample.sex = sex
        sample.cp = cp
        sample.trestbps = trestbps
        sample.chol = chol
        sample.fbs = fbs
        sample.restecg = restecg
        sample.thalach = thalach
        sample.exang = exang
        sample.oldpeak = oldpeak
        sample.slope = slope
        sample.ca = ca
        sample.thal = thal
        sample.target = result['prediction']

        sample.save()

        diagnostic = True
        context = {
            'diagnostic':diagnostic,
            'firstName':firstName,
            'lastName':lastName,
            'classe': result['prediction'][0],
            'proba_non_maladie':result['prediction_proba'][0][0],
            'proba_maladie': result['prediction_proba'][0][1]
        }
    else:
        pass
    return render(request,'home.html',context)


def mylogin(request):
    error = False
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('accueil')

        else:
            error = True
    context = {
        'error':error
    }
    return render(request,'accounts/login.html', context)

def register(request):
    error = False
    if request.method == "POST":
        firstName = request.POST['firstName']
        lastName = request.POST['lastName']
        username = request.POST['username']
        password = request.POST['password']

        user = User()
        user.first_name = firstName
        user.last_name = lastName
        user.username = username
        user.set_password(password)

        user.save()
        login(request,user)
        return redirect('accueil')
    context = {
        'error':error
    }
    return render(request,'accounts/register.html',context)


def mylogout(request):
    logout(request)
    return redirect('home')