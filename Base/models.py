from django.db import models

# Create your models here.

class AddThings(models.Model):
    rasm = models.ImageField(upload_to='media')
    orginal = models.BooleanField(null=True)
    skidkasi = models.IntegerField()
    cost = models.IntegerField()
    skidkasi = models.IntegerField(null=True, blank=True)
    kredit = models.IntegerField(null=True)
    about = models.CharField()
    
    def __str__(self):
        return self.about