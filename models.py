# sync/models.py
from django.db import models

class ChangeLog(models.Model):
    client_id = models.CharField(max_length=100)
    entity_id = models.CharField(max_length=100)
    action = models.CharField(max_length=20)  # CREATE / UPDATE / DELETE
    payload = models.JSONField()
    version = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
