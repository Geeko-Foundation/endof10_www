from django.db import models
from wagtail.models import Page
from wagtail.fields import RichTextField, StreamField
from wagtail import blocks
from wagtail.images.blocks import ImageBlock

# import MultiFieldPanel:
from wagtail.admin.panels import FieldPanel, MultiFieldPanel

# get location info
from django.utils.functional import cached_property
from django.core.cache import cache
from endof10.utilities import client_ip, lookup_location


class HomePage(Page):
    # add the Hero section of HomePage:
    image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        help_text="Homepage image",
    )
    hero_text = models.CharField(
        blank=True,
        max_length=255, help_text="Write an introduction for the site"
    )
    hero_cta = models.CharField(
        blank=True,
        verbose_name="Hero CTA",
        max_length=255,
        help_text="Text to display on Call to Action",
    )

    hero_cta_link = models.ForeignKey(
        "wagtailcore.Page",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        verbose_name="Hero CTA link",
        help_text="Choose a page to link to for the Call to Action",
    )

    body = RichTextField(blank=True)
    body_stream = StreamField([
        ('heading', blocks.CharBlock(form_classname="title")),
        ('paragraph', blocks.RichTextBlock()),
        ('image', ImageBlock()),
        ('supporter', blocks.StructBlock([
            ('heading', blocks.RichTextBlock()),
            ],icon='link')),
        ('cta_button', blocks.StructBlock([
            ('cta_desc', blocks.CharBlock()),
            ('cta_text', blocks.CharBlock()),
            ('cta_link', blocks.CharBlock()),
        ], icon='link',)),
    ],blank=True)

    # modify your content_panels:
    content_panels = Page.content_panels + [
        MultiFieldPanel(
            [
                FieldPanel("image"),
                FieldPanel("hero_text"),
                FieldPanel("hero_cta"),
                FieldPanel("hero_cta_link"),
            ],
            heading="Hero section",
        ),
        FieldPanel('body'),
        FieldPanel('body_stream'),
    ]

    def get_context(self, request, *args, **kwargs):
        ctx = super().get_context(request, *args, **kwargs)
        ctx["location"] = lookup_location(client_ip(request))
        #print('location from home model: '+str(ctx))
        return ctx

    #@cached_property
    #def location(self) -> dict:
    #    """
    #    Proxy/computed field: not stored in DB.
    #    Uses cache to avoid repeated external lookups.
    #    """
    #    if not self.ip_address:
    #        return {}
    #    cache_key = f"loc:{self.ip_address}"
    #    data = cache.get(cache_key)
    #    if data is None:
    #        data = lookup_location(self.ip_address)
    #        cache.set(cache_key, data, 600)  # 10 minutes
    #    return data

    #@property
    #def country(self):
    #    return self.location.get("country")

    #@property
    #def region(self):
    #    return self.location.get("region")
