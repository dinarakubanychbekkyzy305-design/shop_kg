from django.contrib import admin
from .models import Phone

@admin.register(Phone)
class PhoneAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'price', 'battery', 'ram', 'storage', 'is_available')
    list_filter = ('brand', 'is_available')
    search_fields = ('brand', 'model')
