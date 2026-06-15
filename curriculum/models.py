from django.db import models

class Course(models.Model):
    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=250)
    level = models.PositiveIntegerField()
    credits = models.PositiveIntegerField(default=0)
    area = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return f"{self.code} - {self.name}"


class Prerequisite(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='prerequisites')
    required_course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='required_for')

    def __str__(self):
        return f"{self.required_course.code} -> {self.course.code}"
