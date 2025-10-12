# various helper routines
import requests

def client_ip(request):
    #xff = request.META.get("HTTP_X_FORWARDED_FOR")
    #print(xff)
    #return xff.split(",")[0].strip() if xff else request.META.get("REMOTE_ADDR")
    # Respect reverse proxy headers if present
    xff = request.META.get("HTTP_X_FORWARDED_FOR")
    if xff:
        # X-Forwarded-For may contain a list: client, proxy1, proxy2...
        ip = xff.split(",")[0].strip()
    else:
        ip = request.META.get("REMOTE_ADDR", "")

    # Optional: allow explicit ip override for local/dev testing
    if ip in ("127.0.0.1", "::1") and request.GET.get("ip"):
        ip = request.GET["ip"].strip()
    print(ip)
    return ip

class LocationError(Exception):
    pass

def lookup_location(ip: str | None) -> dict:
    """Return a normalized location dict for an IP (or empty dict on failure)."""
    #ip='95.117.248.48'
    #print('client_ip: '+ip)
    if not ip or ip in ("127.0.0.1", "::1"):
        return {}
    client_ip = ip
    fields = "status,message,country,countryCode,region,regionName,city,zip,lat,lon,timezone,isp,org,query"
    url = f"http://ip-api.com/json/{client_ip}?fields={fields}"
    #print(' sending url: '+url)
    try:
        r = requests.get(url, timeout=4)
        r.raise_for_status()
        data = r.json()

    except Exception:
        return {"ok": False, "error": "Unable to lookup location."}

    # normalize to what your app needs
    return {
        "ok": True,
        "status": data.get("status"),
        "message": data.get("message"),
        "country": data.get("country"),
        "country_code": data.get("countryCode"),
        "region": data.get("region"),
        "region_name": data.get("regionName"),
        "city": data.get("city"),
        "postcode": data.get("zip"),
        "latitude": data.get("lat"),
        "longitude": data.get("lon"),
        "timezone": data.get("timezone"),
        "isp": data.get("isp"),
        "org": data.get("org"),
        "query": data.get("query"),
    }



## for location
#import requests
#from django.http import JsonResponse
#from django.views.decorators.http import require_GET
#from django.views.decorators.cache import cache_page

# https://ip-api.com/docs/api:json#test
"""
def _get_client_ip(request):
    # Respect reverse proxy headers if present
    xff = request.META.get("HTTP_X_FORWARDED_FOR")
    if xff:
        # X-Forwarded-For may contain a list: client, proxy1, proxy2...
        ip = xff.split(",")[0].strip()
    else:
        ip = request.META.get("REMOTE_ADDR", "")

    # Optional: allow explicit ip override for local/dev testing
    if ip in ("127.0.0.1", "::1") and request.GET.get("ip"):
        ip = request.GET["ip"].strip()
    return ip


@require_GET
@cache_page(60 * 10)  # cache 10 minutes to be gentle on the API
def location_view(request):
    client_ip = _get_client_ip(request) or ""
    fields = "status,message,country,countryCode,region,regionName,city,zip,lat,lon,timezone,isp,org,query"
    url = f"http://ip-api.com/json/{client_ip}?fields={fields}"
    print(url)
    try:
        resp = requests.get(url, timeout=4)
        resp.raise_for_status()
        data = resp.json()
        print(data)
    except requests.RequestException as e:
        return JsonResponse({"ok": False, "error": str(e)}, status=502)

    # Keep/shape only useful fields (adjust to your needs)
    payload = {
        "ok": True,
        "status": data.get("status"),
        "message": data.get("message"),
        "country": data.get("country"),
        "country_code": data.get("countryCode"),
        "region": data.get("region"),
        "region_name": data.get("regionName"),
        "city": data.get("city"),
        "postcode": data.get("zip"),
        "latitude": data.get("lat"),
        "longitude": data.get("lon"),
        "timezone": data.get("timezone"),
        "isp": data.get("isp"),
        "org": data.get("org"),
        "query": data.get("query"),
    }
    request.session['country_code'] = data.get('countryCode')
    return JsonResponse(payload)

"""
