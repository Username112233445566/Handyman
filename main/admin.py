from django.contrib import admin
from .models.about import About
from .models.contact import Contact
from .models.FAQ import FAQ
from .models.request import Request
from .models.review import Review
from .models.service import Service

from django.utils.html import format_html

from django.contrib.auth.models import Group, User

admin.site.unregister(Group)
admin.site.unregister(User)

# ====================== ABOUT ADMIN ======================
@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ('title', 'display_image', 'completed', 'customers', 'experience', 'price')
    list_filter = ('completed', 'experience')
    search_fields = ('title', 'description')
    readonly_fields = ('display_image',)
    
    def display_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" />', obj.image.url)
        return "No Image"
    display_image.short_description = 'Image Preview'

# ====================== CONTACT ADMIN ======================
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('email', 'phone', 'instagram', 'facebook', 'whatsapp')
    search_fields = ('email', 'phone')
    list_per_page = 20

# ====================== FAQ ADMIN ======================
@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('truncated_question', 'truncated_answer')
    search_fields = ('question', 'answer')
    
    def truncated_question(self, obj):
        return obj.question[:50] + '...' if len(obj.question) > 50 else obj.question
    truncated_question.short_description = 'Question'
    
    def truncated_answer(self, obj):
        return obj.answer[:50] + '...' if len(obj.answer) > 50 else obj.answer
    truncated_answer.short_description = 'Answer'

# ====================== REQUEST ADMIN ======================
@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'truncated_message', 'phone', 'created_at')
    search_fields = ('name', 'email', 'phone')
    list_filter = ('created_at',)
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'
    
    def truncated_message(self, obj):
        return obj.message[:50] + '...' if len(obj.message) > 50 else obj.message
    truncated_message.short_description = 'Message'

# ====================== REVIEW ADMIN ======================
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'truncated_description', 'rating_stars', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at',)
    
    def rating_stars(self, obj):
        return '★' * obj.rating + '☆' * (5 - obj.rating)
    rating_stars.short_description = 'Rating'
    
    def truncated_description(self, obj):
        return obj.description[:50] + '...' if len(obj.description) > 50 else obj.description
    truncated_description.short_description = 'Description'

# ====================== SERVICE ADMIN ======================
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'display_image', 'price')
    search_fields = ('title',)
    list_per_page = 20
    
    def display_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" />', obj.image.url)
        return "No Image"
    display_image.short_description = 'Image Preview'