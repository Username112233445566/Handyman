from rest_framework import generics
from .models.about import About
from .models.contact import Contact
from .models.FAQ import FAQ
from .models.request import Request
from .models.review import Review
from .models.service import Service
from .serializers import AboutSerializer, ContactSerializer, ReviewSerializer, FAQSerializer, RequestSerializer, ServiceSerializer


class AboutView(generics.ListAPIView):
    queryset = About.objects.all()
    serializer_class = AboutSerializer


class ContactView(generics.ListAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer


class ReviewView(generics.ListAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


class FAQView(generics.ListAPIView):
    queryset = FAQ.objects.all()
    serializer_class = FAQSerializer


class RequestView(generics.ListAPIView):
    queryset = Request.objects.all()
    serializer_class = RequestSerializer


class ServiceView(generics.ListAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer