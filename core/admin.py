from django.contrib import admin
from .models import (
    SiteSettings, ContentBlock, Service, GalleryImage, SuccessStory, Enquiry,
)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ContentBlock)
class ContentBlockAdmin(admin.ModelAdmin):
    list_display = ("key", "preview")
    search_fields = ("key", "value")

    @admin.display(description="Value")
    def preview(self, obj):
        return obj.value[:80]


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "published")
    list_editable = ("order", "published")


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ("caption", "category", "published", "order")
    list_editable = ("published", "order")
    list_filter = ("category", "published")


@admin.register(SuccessStory)
class SuccessStoryAdmin(admin.ModelAdmin):
    list_display = ("name", "background", "published", "order")
    list_editable = ("published", "order")


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "category", "created_at", "read")
    list_filter = ("category", "read", "created_at")
    search_fields = ("name", "email", "message")
    readonly_fields = ("name", "email", "phone", "category", "message",
                       "consent", "created_at")
    actions = ["mark_read"]

    @admin.action(description="Mark selected as read")
    def mark_read(self, request, queryset):
        queryset.update(read=True)