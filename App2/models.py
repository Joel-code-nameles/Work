from django.db import models

# Create your models here.
class Register(models.Model):
    username = models.CharField(max_length=255, null=True, blank=True)
    email = models.EmailField(max_length=255, null=True, blank=True)
    course = models.CharField(max_length=255, null=True, blank=True)
    assignment = models.CharField(max_length=255, null=True, blank=True)
    file = models.FileField(upload_to='assignments/')
    notes = models.TextField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.assignment