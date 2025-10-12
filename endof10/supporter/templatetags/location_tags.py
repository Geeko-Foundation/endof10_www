from django import template
from django.utils.safestring import mark_safe
import pycountry
from supporter.models import Locations

register = template.Library()


@register.inclusion_tag("includes/place.html", takes_context=True)
def get_locations(context):
    all_locations = Locations.objects.all()
    print(all_locations[0].name)
    return {
        "all_locations": all_locations,
    }

@register.inclusion_tag("includes/place.html", takes_context=True)
def get_locations_all(context):
    request = context.get("request")
    qs = Locations.objects.all().order_by("name")

    if request:
        code = request.session.get("country_code")
        if code:                              # e.g. "DE"
            qs = qs.filter(addressCountry__iexact=code)
    return {"all_locations": qs}

@register.simple_tag
def get_countries():
    all_locations = Locations.objects.values('addressCountry').distinct()
    all_countries = ''
    for place in all_locations:
        country = pycountry.countries.get(alpha_2=place.get('addressCountry'))
        all_countries += country.name+', '
    return all_countries

