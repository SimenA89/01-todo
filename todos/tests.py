from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Todo


class TodoViewsTests(TestCase):
    def test_create_todo_valid(self):
        response = self.client.post(
            reverse("todos:todo_create"),
            {
                "title": "Handle",
                "description": "Kjøp melk",
                "due_date": (timezone.now() + timedelta(hours=1)).isoformat(timespec="minutes"),
                "resolved": False,
            },
        )
        self.assertRedirects(response, reverse("todos:todo_list"))
        self.assertEqual(Todo.objects.count(), 1)
        todo = Todo.objects.first()
        self.assertEqual(todo.title, "Handle")
        self.assertFalse(todo.resolved)

    def test_create_todo_requires_title(self):
        response = self.client.post(reverse("todos:todo_create"), {"title": ""})
        self.assertEqual(response.status_code, 200)
        form = response.context["form"]
        self.assertIn("title", form.errors)
        self.assertEqual(Todo.objects.count(), 0)

    def test_edit_todo_updates_fields(self):
        todo = Todo.objects.create(title="Gammel", description="desc")
        response = self.client.post(
            reverse("todos:todo_edit", args=[todo.pk]),
            {"title": "Ny tittel", "description": "Ny desc", "resolved": True},
        )
        self.assertRedirects(response, reverse("todos:todo_list"))
        todo.refresh_from_db()
        self.assertEqual(todo.title, "Ny tittel")
        self.assertTrue(todo.resolved)
        self.assertEqual(todo.description, "Ny desc")

    def test_toggle_resolved_switches_state(self):
        todo = Todo.objects.create(title="Toggle meg", resolved=False)
        url = reverse("todos:todo_toggle_resolved", args=[todo.pk])

        first = self.client.get(url)
        self.assertRedirects(first, reverse("todos:todo_list"))
        todo.refresh_from_db()
        self.assertTrue(todo.resolved)

        second = self.client.get(url)
        self.assertRedirects(second, reverse("todos:todo_list"))
        todo.refresh_from_db()
        self.assertFalse(todo.resolved)

    def test_delete_todo_removes_object(self):
        todo = Todo.objects.create(title="Slett meg")
        response = self.client.post(reverse("todos:todo_delete", args=[todo.pk]))
        self.assertRedirects(response, reverse("todos:todo_list"))
        self.assertFalse(Todo.objects.filter(pk=todo.pk).exists())

    def test_list_view_shows_todo(self):
        Todo.objects.create(title="Synlig todo")
        response = self.client.get(reverse("todos:todo_list"))
        self.assertContains(response, "Synlig todo")


class TodoModelTests(TestCase):
    def test_is_overdue_true_when_past_and_unresolved(self):
        todo = Todo(
            title="Forfalt",
            resolved=False,
            due_date=timezone.now() - timedelta(hours=1),
        )
        self.assertTrue(todo.is_overdue())

    def test_is_overdue_false_when_future(self):
        todo = Todo(
            title="Ikke forfalt",
            resolved=False,
            due_date=timezone.now() + timedelta(hours=1),
        )
        self.assertFalse(todo.is_overdue())

    def test_is_overdue_false_when_resolved(self):
        todo = Todo(
            title="Løst",
            resolved=True,
            due_date=timezone.now() - timedelta(hours=1),
        )
        self.assertFalse(todo.is_overdue())


