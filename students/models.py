from django.db import models

class Student(models.Model):
    rut = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=200)
    career = models.CharField(max_length=200, blank=True)
    current_level = models.PositiveIntegerField(default=1)
    cohort = models.CharField(max_length=20, blank=True)
    status = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.rut} - {self.name}"


class CappRecord(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='capp_records')
    course_code = models.CharField(max_length=50)
    course_name = models.CharField(max_length=250)
    status = models.CharField(max_length=100)  # Aprobado, Reprobado, Pendiente
    grade = models.CharField(max_length=20, blank=True)
    credits = models.PositiveIntegerField(default=0)

    def is_approved(self):
        return self.status.strip().lower() in ['aprobado', 'aprobada', 'aprob']

    def __str__(self):
        return f"{self.student.rut} - {self.course_code} - {self.status}"
