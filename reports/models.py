from django.db import models

class Report(models.Model):
    chat_id = models.BigIntegerField()
    chat_title = models.CharField(max_length=255)
    chat_link = models.CharField(max_length=255, blank=True)
    chat_type = models.CharField(max_length=50)
    participant_count = models.IntegerField(null=True, blank=True)
    sender_id = models.BigIntegerField()
    sender_name = models.CharField(max_length=255)
    sender_username = models.CharField(max_length=255, blank=True, null=True)
    sender_link = models.CharField(max_length=255, blank=True)
    sender_flags = models.JSONField(default=list)
    message_id = models.BigIntegerField()
    message_link = models.CharField(max_length=255, blank=True)
    timestamp = models.CharField(max_length=50)
    matched_keywords = models.JSONField()
    highest_weight = models.IntegerField()
    media_info = models.TextField(blank=True, null=True)
    forward_info = models.TextField(blank=True, null=True)
    reply_info = models.TextField(blank=True, null=True)
    original_post_link = models.CharField(max_length=255, blank=True, null=True)
    message_text = models.TextField()
    stats = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Report {self.id} - {self.chat_title} ({self.timestamp})"