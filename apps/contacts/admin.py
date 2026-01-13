from django.contrib import admin
from apps.contacts.models import ContactStatus, Contact

# Register your models here.
@admin.register(ContactStatus)
class ContactStatusAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)

@admin.register(Contact)
class ContactsAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name","last_name", "email", "phone_number", "city", "status", "created_at")
    list_filter = ("status", "city", "created_at")
    search_fields = ("first_name", "last_name", "email", "phone")
    ordering = ("-created_at",)