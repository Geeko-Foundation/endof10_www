from .utilities import client_ip, lookup_location

class LocationMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        data = lookup_location(client_ip(request))
        print('\nmiddleware: '+str(data))
        if "country" not in request.session:
            data = lookup_location(client_ip(request))
            request.session["country"] = data.get("country") or "Unknown"
            request.session["country_code"] = data.get("country_code") or "XX"
            request.session["region"] = data.get("region") or "Unknown"
            request.session["region_name"] = data.get("region_name") or "Unknown"
            request.session["latitude"] = data.get("latitude") or "0.0"
            request.session["longitude"] = data.get("longitude") or "0.0"
            # Optionally set a shorter expiry so it refreshes
            request.session.set_expiry(60 * 60)  # 1hr
            print('set location in middleware')
        return self.get_response(request)
