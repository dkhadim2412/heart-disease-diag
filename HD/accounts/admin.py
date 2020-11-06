from django.contrib import admin
from accounts.models import *

class PatientAdmin(admin.ModelAdmin):
    list_display = ('user','sex','telephone','adresse')

class DoctorAdmin(admin.ModelAdmin):
    list_display = ('user','telephone','hopital','adresse','sexe')


admin.site.register(Patient,PatientAdmin)
admin.site.register(Doctor,DoctorAdmin)
admin.site.register(Dataset)
