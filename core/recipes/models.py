from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class recipes(models.Model):

    user = models.ForeignKey(User, on_delete= models.SET_NULL, null=True)

    Recipes_name = models.CharField(max_length=50)
    Description = models.TextField(blank=True)
    image = models.ImageField(upload_to='data/')
    views = models.IntegerField(default=0)

    def __str__(self):
        return self.Recipes_name
