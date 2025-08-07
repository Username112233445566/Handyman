from rest_framework import serializers

from .models.about import About
from .models.contact import Contact
from .models.FAQ import FAQ
from .models.request import Request
from .models.review import Review
from .models.service import Service


class AboutSerializer(serializers.ModelSerializer):
    class Meta:
        model = About
        fields = ['title', 'image', 'description', 'completed', 'customers', 'experience', 'price']


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ['email', 'phone', 'instagram', 'facebook', 'whatsapp']


class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = ['question', 'answer']


class RequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Request
        fields = ['name', 'phone', 'email', 'message', 'created_at']


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['name', 'description', 'rating', 'created_at']


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['title', 'image', 'price']