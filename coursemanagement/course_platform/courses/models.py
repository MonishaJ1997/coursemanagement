from django.db import models

# Create your models here.
from django.db import models


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    courses = models.ManyToManyField(
        Course,
        related_name='courses',   # reverse access from Course → teachers
        blank=True
    )

    def __str__(self):
        return self.name


class Lesson(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='lessons'   # reverse access from Course → lessons
    )

    def __str__(self):
        return f"{self.title} ({self.course.title})"
