from django.contrib import admin
from adminsortable2.admin import SortableAdminMixin
from .models import SliderImage

@admin.register(SliderImage)
class SliderImageAdmin(SortableAdminMixin, admin.ModelAdmin):

    list_display = ('preview', 'title', 'order')
    list_display_links = ('title',)

    def preview(self, obj):

        if obj.image:

            return f'<img src="{obj.image.url}", width = "240"/>'

        return ''

    preview.allow_tags = True
    preview.short_description = 'Картинка'