from django import template
from wagtail.models import Site
from base.models import FooterText
from urllib3.util.connection import allowed_gai_family

register = template.Library()


@register.inclusion_tag("base/includes/footer_text.html", takes_context=True)
def get_footer_text(context):
    footer_text = context.get("footer_text", "")
    if not footer_text:
        instance = FooterText.objects.filter(live=True).first()
        footer_text = instance.body if instance else ""

    all_footer_text = FooterText.objects.all()
    return {
        "footer_text": footer_text,
        "all_footer_text": all_footer_text,
    }

@register.simple_tag(takes_context=True)
def get_footer_level3_pages(context):
    """Return all level-3 pages (grandchildren of the site root)."""
    request = context.get("request")
    # Safely find the current site
    site = getattr(request, "site", None)
    if site is None:
        site = Site.find_for_request(request)
    root = site.root_page
    #for d in root.get_descendants().live():
    #    print(d.title)

    return root.get_descendants().live().filter(depth=root.depth + 1)
