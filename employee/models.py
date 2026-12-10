from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    job_title = models.CharField(max_length=100)
    salary = models.IntegerField()
    is_full_time = models.BooleanField(default=True)

    def __str__(self):
        return self.name
# Create your models here.
