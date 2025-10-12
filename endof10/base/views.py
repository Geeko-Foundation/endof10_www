from django.shortcuts import render

## for location
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.views.decorators.cache import cache_page
from endof10.utilities import lookup_location

def _client_ip(request):
    xff = request.META.get("HTTP_X_FORWARDED_FOR")
    if xff:
        return xff.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR")

@require_GET
@cache_page(60 * 10)  # cache 10 minutes to be gentle on the API
def location_view(request):
    ip = request.GET.get("ip") or _client_ip(request)
    data = lookup_location(ip)
    request.session['country'] = data['country']

    #return JsonResponse({"ok": bool(data), "data": data})
    return JsonResponse(data)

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
