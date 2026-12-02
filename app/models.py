from django.db import models

# Create your models here.

class CourseChoices(models.TextChoices):

      BCA = 'BCA','BCA'
      
      MBA = 'MBA','MBA'
      
      BCOM = 'BCOM','BCOM'
      
class student(models.Model):

    name = models.CharField(max_length=25)

    roll_number = models.CharField(max_length=10)
   
    course  = models.CharField(max_length=20,choices=CourseChoices.choices)
    
    age = models.CharField(max_length=10)
    
    place = models.CharField(max_length=10)


    def __str__(self):
         
         return self.name

class Meta :

     verbose_name = 'student'

     verbose_name_plural = 'student'