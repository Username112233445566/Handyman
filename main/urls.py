from django.urls import path
from .views import AboutView, ServiceView, ReviewView, ContactView, FAQView, RequestView

urlpatterns = [
    path('about/', AboutView.as_view(), name='about'),
    path('services/', ServiceView.as_view(), name='services'),
    path('reviews/', ReviewView.as_view(), name='reviews'),
    path('contact/', ContactView.as_view(), name='contact'),
    path('faq/', FAQView.as_view(), name='faq'),
    path('request/', RequestView.as_view(), name='request'),
]