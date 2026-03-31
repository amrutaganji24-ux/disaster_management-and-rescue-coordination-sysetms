from django.db import models


class VictimReport(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(null=True, blank=True)
    location = models.CharField(max_length=200)
    gps = models.CharField(max_length=100, blank=True)
    injury = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    reporter = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    image = models.ImageField(upload_to='reports/', null=True, blank=True)

    status = models.CharField(max_length=20, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Victim(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(null=True, blank=True)
    location = models.CharField(max_length=200)
    gps = models.CharField(max_length=100, blank=True)
    injury = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    reporter = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    image = models.ImageField(upload_to='victims/', null=True, blank=True)

    status = models.CharField(max_length=20, default="active")

    def __str__(self):
        return self.name