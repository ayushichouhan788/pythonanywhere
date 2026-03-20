from django.db import models

class historicalplaces(models.Model):
    name=models.CharField(max_length=200)
    description=models.TextField()
    location=models.CharField(max_length=200)

def __str__(self):
    return self.historical


class templeplaces(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()
    temple=models.CharField(max_length=100)

def __str__(self):
    return self.temple

class contact(models.Model):
    name=models.CharField(max_length=200)
    email = models.EmailField()
    message = models.TextField()

def __str__(self):
    return self.contact
