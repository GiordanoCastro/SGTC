from django.db import models
from curriculum.models import Course

class SemesterOffering(models.Model):
    period = models.CharField(max_length=20)  # Ejemplo: 202610
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    nrc = models.CharField(max_length=50, blank=True)
    section = models.CharField(max_length=50, blank=True)
    teacher = models.CharField(max_length=200, blank=True)
    modality = models.CharField(max_length=100, blank=True)
    seats = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.period} - {self.course.code} - {self.section}"


class ScheduleBlock(models.Model):
    offering = models.ForeignKey(SemesterOffering, on_delete=models.CASCADE, related_name='schedule_blocks')
    day = models.CharField(max_length=20)
    start_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)
    room = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.offering} - {self.day} {self.start_time}-{self.end_time}"
