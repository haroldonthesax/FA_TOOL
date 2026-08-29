from django.contrib import admin
from .models import (
    FailureEventStatus, InvestigationStatus, CorrectiveActionStatus,
    FailureEvent, Investigation, CorrectiveAction, Attachment, JiraLink,
)

admin.site.register(FailureEventStatus)
admin.site.register(InvestigationStatus)
admin.site.register(CorrectiveActionStatus)
admin.site.register(FailureEvent)
admin.site.register(Investigation)
admin.site.register(CorrectiveAction)
admin.site.register(Attachment)
admin.site.register(JiraLink)

# Register your models here.
