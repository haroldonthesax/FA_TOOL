import uuid
from django.db import models


class FailureEventStatus(models.Model):
    code = models.CharField(max_length=50, primary_key=True)
    display_name = models.CharField(max_length=100)
    sort_order = models.IntegerField(default=0)

    class Meta:
        ordering = ['sort_order']

    def __str__(self):
        return self.display_name


class InvestigationStatus(models.Model):
    code = models.CharField(max_length=50, primary_key=True)
    display_name = models.CharField(max_length=100)
    sort_order = models.IntegerField(default=0)

    class Meta:
        ordering = ['sort_order']

    def __str__(self):
        return self.display_name


class CorrectiveActionStatus(models.Model):
    code = models.CharField(max_length=50, primary_key=True)
    display_name = models.CharField(max_length=100)
    sort_order = models.IntegerField(default=0)

    class Meta:
        ordering = ['sort_order']

    def __str__(self):
        return self.display_name


class FailureEvent(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    primary_serial_number = models.CharField(max_length=100, db_index=True)
    date_reported = models.DateField()
    reporter = models.CharField(max_length=150)
    symptom = models.TextField()
    status = models.ForeignKey(
        FailureEventStatus, on_delete=models.PROTECT, related_name='failure_events'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.primary_serial_number} — {self.status}"


class Investigation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    failure_event = models.ForeignKey(
        FailureEvent, on_delete=models.CASCADE, related_name='investigations'
    )
    root_cause_serial_number = models.CharField(max_length=100, blank=True, null=True)
    root_cause_narrative = models.TextField(blank=True)
    investigator = models.CharField(max_length=150)
    date_opened = models.DateField()
    date_closed = models.DateField(blank=True, null=True)
    status = models.ForeignKey(
        InvestigationStatus, on_delete=models.PROTECT, related_name='investigations'
    )

    def __str__(self):
        return f"Investigation {self.id} ({self.status})"


class CorrectiveAction(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    investigation = models.ForeignKey(
        Investigation, on_delete=models.CASCADE, related_name='corrective_actions'
    )
    description = models.TextField()
    owner = models.CharField(max_length=150)
    due_date = models.DateField(blank=True, null=True)
    status = models.ForeignKey(
        CorrectiveActionStatus, on_delete=models.PROTECT, related_name='corrective_actions'
    )

    def __str__(self):
        return f"CAPA {self.id} ({self.status})"


class Attachment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    investigation = models.ForeignKey(
        Investigation, on_delete=models.CASCADE, related_name='attachments'
    )
    file = models.FileField(upload_to='attachments/%Y/%m/')
    file_type = models.CharField(max_length=50, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Attachment {self.id}"


class JiraLink(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    investigation = models.ForeignKey(
        Investigation, on_delete=models.CASCADE, related_name='jira_links'
    )
    jira_key = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.jira_key

# Create your models here.
