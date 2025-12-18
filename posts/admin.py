from django.contrib import admin

from .models import Author, Category, Post,Tag

admin.site.register(Author)
admin.site.register(Category)
admin.site.register(Post)



@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)
    date_hierarchy = 'created_at'