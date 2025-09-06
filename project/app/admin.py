from django.contrib import admin

from app.models import card
class cardadmin(admin.ModelAdmin):
    list_display = ('image', 'title', 'paragraph')

admin.site.register(card)