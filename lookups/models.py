from django.db import models
from core.mixins import NamedMixin, OrderedMixin, SlugMixin, TimestampMixin


class Tag(TimestampMixin, OrderedMixin, NamedMixin, SlugMixin):
    """Free-form tags for courses"""


class Topic(TimestampMixin, OrderedMixin, NamedMixin, SlugMixin):
    """Structured Taxonomy for courses(e.g., "Python", Django",)."""
