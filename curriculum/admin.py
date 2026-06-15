from django.contrib import admin
from .models import Course, Prerequisite

admin.site.register(Course)
admin.site.register(Prerequisite)
