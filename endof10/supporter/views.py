from django.shortcuts import render
from .models import Locations
import json

# Create your views here.
def import_data(request):
    if request.method == 'POST' and request.FILES['json_file']:
        json_file = request.FILES['json_file']
        data = json.load(json_file)
        for item in data:
            print(item["name"])
            try:
                rec = Locations(
                    name=item["name"],
                    description=item["description"],
                    url=item["url"],
                    streetAddress=item["streetAddress"],
                    postalCode=item["postalCode"],
                    addressLocality=item["addressLocality"],
                    addressRegion=item["addressRegion"],
                    addressCountry=item["addressCountry"],
                    latitude=item["latitude"],
                    longitude=item["longitude"],
                    email=item["email"],
                    openingHours=item["openingHours"],
                    estimatedCost=item["estimatedCost"]
                )
                rec.save()
            except:
                print("Error saving "+item["name"])
        return render(request, 'result.html')
    return render(request, 'load.html')
