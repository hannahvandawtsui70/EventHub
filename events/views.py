from django.db import models
from django.db.models import Q, F
from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from .models import Event, Category
from .serializers import EventSerializer, CategorySerializer


def get_active_events():
    return Event.objects.filter(
        is_active=True
    ).select_related(
        'category',
        'organizer'
    ).prefetch_related(
        'registered_attendees'
    )


def get_filtered_events():
    return Event.objects.filter(
        Q(price__lt=50) | Q(category__slug='webdev')
    )


def get_full_events():
    return Event.objects.annotate(
        attendee_count=models.Count('registered_attendees')
    ).filter(
        attendee_count__gt=F('max_capacity')
    )


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return get_active_events()


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]