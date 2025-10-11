from django import template

from base.models import SupporterLink
from urllib3.util.connection import allowed_gai_family

register = template.Library()


@register.inclusion_tag("base/includes/supporter_links.html", takes_context=True)
def get_supporter_links(context):
    #supporter_link = context.get("supporter_link", "")
    #if not supporter_link:
    #    instance = supporter_link.objects.filter()
    #    #print(instance.name)
    #    #footer_text = instance.body if instance else ""
    all_supporter_links = SupporterLink.objects.all()
    print(all_supporter_links.first().name)
    return {
        "all_supporter_links": all_supporter_links,
    }
