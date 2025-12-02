from django.contrib import admin
from .models import Post

class Postadmin(admin.ModelAdmin):
    list_display = ['id', 'titel', 'date']

admin.site.register(Post, Postadmin)