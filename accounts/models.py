from django.db import models

# Create your models here.
class Students(models.Model):
    name = models.CharField(max_length=60)
    student_id = models.IntegerField()
    date_of_birth = models.DateField()
    department = models.CharField(max_length=100)
    emil = models.EmailField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField(max_length=200)
    images = models.ImageField(upload_to='media/', null= True, blank= True)
