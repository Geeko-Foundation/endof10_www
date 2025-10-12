from django.db import models

# Add these:
from wagtail.models import Page
from wagtail.fields import RichTextField


class SupporterLinks(Page):
    name = models.CharField(max_length=250)
    href  = models.CharField(max_length=250)
    icon = models.CharField(max_length=250)
    date = models.DateField("Date Posted", auto_created=True, null=True)
    content_panels = Page.content_panels + ["name", "href", "icon", "date"]

# Create your models here.
class Locations(models.Model):
    name = models.CharField(max_length=250, unique=True)
    description = models.TextField(null=True, blank=True)
    url = models.URLField()
    streetAddress = models.CharField(null=True,max_length=250)
    postalCode = models.CharField(null=True,max_length=250)
    addressLocality = models.CharField(null=True,max_length=250)
    addressRegion = models.CharField(null=True,max_length=250)
    addressCountry = models.CharField(null=True,max_length=250)
    latitude = models.FloatField(null=True)
    longitude = models.FloatField(null=True)
    email = models.EmailField(null=True)
    openingHours = models.TextField(null=True)
    estimatedCost = models.CharField(null=True,max_length=250)
    content_panels = Page.content_panels + ["name",
                                            "description",
                                            "url",
                                            "streetAddress",
                                            "postalCode",
                                            "addressLocality",
                                            "addressRegion",
                                            "addressCountry",
                                            "latitude",
                                            "longitude",
                                            "email",
                                            "openingHours",
                                            "estimatedCost"]

