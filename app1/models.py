from django.db import models

# Create your models here.

class Student(models.Model):
    std_id = models.AutoField(primary_key=True)
    std_name = models.CharField(max_length=20)
    std_age = models.IntegerField()
    std_place = models.CharField(max_length=30)

    class Meta :
        db_table = 'student_table'


class course(models.Model):
    course_id = models.IntegerField()
    course_name = models.CharField(max_length=20)
    course_duration = models.IntegerField()
    course_description = models.CharField(max_length=255)
    
    class Meta :
        db_table = "course_table"


class product(models.Model):
    product_id = models.AutoField(primary_key=True)
    product_name = models.CharField(max_length=20)
    product_price = models.IntegerField()
    product_stock = models.IntegerField()

    class Meta :
        db_table = "product_table"

class category(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=20)
    category_description = models.CharField(max_length=50)

    class Meta :
        db_table = "category"