from django.db import models
from django.contrib.auth.models import User

class Doctor(models.Model):
    sexes = (
        ('M','masculin'),
        ('F', 'feminin')
    )

    user = models.OneToOneField(User,on_delete=models.CASCADE)
    hopital = models.CharField(max_length=300)
    adresse = models.CharField(max_length=300)
    telephone = models.CharField(max_length=9)
    sexe = models.CharField(max_length=1,choices=sexes)
    photo = models.ImageField(upload_to="images/profils/")

    def __str__(self):
        return '{} {}'.format(self.user.first_name, self.user.last_name)


class Patient(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    telephone = models.CharField(max_length=9)
    adresse = models.CharField(max_length=300)
    photo = models.ImageField(upload_to="images/profils/",null=True)
    age = models.IntegerField(null=True)
    sex = models.IntegerField(null=True)
    cp = models.IntegerField(null=True)
    trestbps = models.FloatField(null=True)
    chol = models.FloatField(null=True)
    fbs = models.FloatField(null=True)
    restecg = models.IntegerField(null=True)
    thalach = models.FloatField(null=True)
    exang = models.FloatField(null=True)
    oldpeak = models.FloatField(null=True)
    slope = models.FloatField(null=True)
    ca = models.IntegerField(null=True)
    thal = models.IntegerField(null=True)
    target = models.IntegerField(null=True)

    def __str__(self):
        return '{} {}'.format(self.user.first_name, self.user.last_name)

 
    
class Dataset(models.Model):

    firstName = models.CharField(max_length=255)
    lastName = models.CharField(max_length=255)
    age = models.IntegerField(null=True)
    sex = models.IntegerField(null=True)
    cp = models.IntegerField(null=True)
    trestbps = models.FloatField(null=True)
    chol = models.FloatField(null=True)
    fbs = models.FloatField(null=True)
    restecg = models.IntegerField(null=True)
    thalach = models.FloatField(null=True)
    exang = models.FloatField(null=True)
    oldpeak = models.FloatField(null=True)
    slope = models.FloatField(null=True)
    ca = models.IntegerField(null=True)
    thal = models.IntegerField(null=True)
    target = models.IntegerField(null=True)

    def __str__(self):
        return '{} {}'.format(self.firstName, self.lastName)



class FeedBack(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    content = models.TextField()

    def __str__(self):
        return 'Dr {} to {}'.format(self.doctor, self.patient)