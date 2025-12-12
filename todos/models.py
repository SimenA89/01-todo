from django.db import models
from django.utils import timezone


class Todo(models.Model):
    title = models.CharField(max_length=200, verbose_name="Tittel")
    description = models.TextField(blank=True, verbose_name="Beskrivelse")
    due_date = models.DateTimeField(null=True, blank=True, verbose_name="Forfallsdato")
    resolved = models.BooleanField(default=False, verbose_name="Løst")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Opprettet")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Oppdatert")

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Todo"
        verbose_name_plural = "Todos"

    def __str__(self):
        return self.title

    def is_overdue(self):
        """Sjekk om todo-en er forfalt"""
        if self.due_date and not self.resolved:
            return timezone.now() > self.due_date
        return False


