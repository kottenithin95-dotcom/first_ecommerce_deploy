from django.db import models
from django.core.validators import RegexValidator

class college_student_details(models.Model):
    stu_id=models.IntegerField(unique=True)
    stu_name=models.CharField(max_length=40)
    stu_branch=models.CharField(max_length=10)

    gender=[
        ('male','MALE'),
        ('female','FEMALE'),
        ('others','OTHERS'),
    ]
    col_year=[
        ('first_year','FIRST_YEAR'),
        ('second_yeay','SECOND_YEAR'),
        ('third_year','THIRD_YEAR'),
        ('fourth_year','FOURTH_YEAR')
    ]
    stu_gender=models.CharField(max_length=10,choices=gender)
    stu_year=models.CharField(max_length=15,choices=col_year)
    
    regex_mobile=RegexValidator(r'[6-9][0-9]{9}')
    stu_mobile1=models.BigIntegerField(unique=True)

    stu_image=models.ImageField(upload_to='images/',null=True,blank=True)
    stu_resume1=models.FileField(upload_to='files/',null=True,blank=True)
