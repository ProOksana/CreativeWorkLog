from django.contrib import admin
from django.contrib.auth.models import User
from .models import *

# Register your models here.
admin.site.register(Employee)
admin.site.register(Technical)
admin.site.register(Log)
