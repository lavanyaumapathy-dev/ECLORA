from django.contrib import admin
from .models import Entry
@admin.register(Entry)
class EntryAdmin(admin.ModelAdmin):
    list_display=("name","kind","date"); list_filter=("kind",); search_fields=("name","summary")
