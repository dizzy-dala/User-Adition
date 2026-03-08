from django.db import models

# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=150)
    photo = models.ImageField(upload_to="uploads", default="a.png")
    email = models.EmailField(unique=True)
    # store a hashed password rather than plain text
    password = models.CharField(max_length=128)
    mobile_number = models.CharField(max_length=15)
    date_of_birth = models.DateField()

    def __str__(self):
        return self.name