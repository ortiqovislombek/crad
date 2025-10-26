from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'create_at', 'update_at')
    search_fields = ('title', 'desc')
    list_filter = ('create_at',)
