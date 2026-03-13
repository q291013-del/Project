from django.db import models

class PortFolio(models.Model):
    image = models.ImageField()
    title = models.CharField()
    link = models.URLField()
    text = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.title

class Contact(models.Model):
    name = models.CharField()
    email = models.EmailField()
    subject = models.TextField()
    text = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name