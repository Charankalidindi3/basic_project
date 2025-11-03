from django.db import models

# Create your models here.
class Family(models.Model):
    # Family Tree Starts from Old to Young
    # first_name = models.CharField(max_length=50)
    # second_name = models.CharField(max_length=50)
    # third_name = models.CharField(max_length=50)
    # fourth_name = models.CharField(max_length=50)
    # fifth_name = models.CharField(max_length=50)
    # six_name = models.CharField(max_length=50)
    first_name =models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    age = models.IntegerField()
    photo =models.ImageField(upload_to='images')
    email = models.EmailField(max_length=100,unique=True)
    phoneNo = models.CharField(max_length=12, blank=True)
    relation = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.first_name +" "+ self.last_name


