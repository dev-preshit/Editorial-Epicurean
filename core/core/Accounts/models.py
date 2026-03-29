from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Auth(models.Model):
    user = models.ForeignKey(User, on_delete= models.SET_NULL, null=True)
    age = models.IntegerField(null=True,blank=True)

    def __str__(self):
        return self.user.username
