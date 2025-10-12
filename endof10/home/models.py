from django.db import models

from wagtail.models import Page
from wagtail.fields import RichTextField
from django.db.models import IntegerField

from django.contrib import admin
from django.db.models import Model
import django.db.models


class HomePage(Page):
    body = RichTextField(blank=True)

    content_panels = Page.content_panels + ["body"]


class StreetLocation(Model):
    # Todo:Link to OpenSTreetmap? Maybe
    street_address = models.TextField()
    postal_code = models.TextField()
    # Maybe this could be a dropdown with the options?
    # Maybe there is some potential for https://pypi.org/project/django-countries/#countryfield
    country_code = models.TextField()
    region = models.TextField()


admin.site.register(StreetLocation)


class MapLocation(Model):
    latitude = models.FloatField()
    longitude = models.FloatField()


admin.site.register(MapLocation)


class CombinedLocation(Model):
    name = models.TextField(null=True)
    street_location = models.OneToOneField(
        to=StreetLocation, on_delete=models.PROTECT, null=True
    )
    map_location = models.OneToOneField(
        to=MapLocation, on_delete=models.PROTECT, null=True
    )
    # There is some huge potential wasted when we use this just as a string, but
    # its a rabbit hole trying to model recurring events using times. String works best for now I assume.
    opening_hours = models.TextField()
    email = models.TextField(null=True)
    telephone = models.TextField()
    # Todo: There is some potential for validations, but not quite sure how
    # to do that best/if this is helpfull.

    class Meta:
        verbose_name = "Place"


admin.site.register(CombinedLocation)


# This could be used to import the current from the current json based
# workflow to improve tracabillity
class EventImport(Model):
    rawjson = models.TextField()
    json = models.JSONField()
    resulting_location = models.OneToOneField(
        to=CombinedLocation, on_delete=models.PROTECT
    )


admin.site.register(EventImport)


# There is some potential for simplification/improved overview,
# e.g. one could store the last update, last updated by, imported by, source.
# But this should be disscussed not done in advance in case it is not needet.
class Event(Model):
    name = models.TextField()
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    language = models.TextField()
    url = models.URLField()
    description = models.TextField()
    email = models.EmailField(null=True)
    estimated_cost = models.TextField()
    event_location = models.OneToOneField(
        to=CombinedLocation, on_delete=models.PROTECT, null=True
    )


admin.site.register(Event)
