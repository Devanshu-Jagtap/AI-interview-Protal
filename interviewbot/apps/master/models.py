from django.db import models


# Create your models here.

class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.name
    
class Experience(models.Model):
    years_of_experience = models.PositiveIntegerField(default=0)

    

class InterviewStatus(models.Model):
    status = models.CharField(max_length=50, unique=True) 

    def __str__(self):
        return self.status
    