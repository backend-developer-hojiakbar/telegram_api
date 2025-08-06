from django.contrib import admin
from .models import Report

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('id', 'chat_title', 'timestamp', 'highest_weight', 'created_at')
    list_filter = ('chat_type', 'highest_weight')
    search_fields = ('chat_title', 'sender_name', 'message_text')
    date_hierarchy = 'created_at'