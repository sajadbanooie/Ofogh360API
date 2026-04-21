from django.contrib.auth.models import User
from django.db import models

from ofogh360 import settings
from ofogh360api.storage import ImagePredictStorage

class ImagePredict(models.Model):
    data = models.JSONField()
    image = models.FileField(storage=ImagePredictStorage())


class Item(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    price = models.IntegerField()


class Vendor(models.Model):
    name = models.CharField(max_length=100)



class Shop(models.Model):
    name = models.CharField(max_length=100)
    region = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE)


class Record(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE)
    count = models.IntegerField(default=0)
    images = models.ManyToManyField(ImagePredict)
