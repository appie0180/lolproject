from django.contrib import admin
from .models import lolPost

@admin.register(lolPost)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'posted_at', 'category')
    fields = ('title', 'content', 'category', 'image')








