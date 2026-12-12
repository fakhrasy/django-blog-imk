from django.test import SimpleTestCase
from django.urls import resolve

from blog import views


class SiswaPageTests(SimpleTestCase):
    """Smoke tests for the student roster page."""

    def test_siswa_page_renders(self):
        response = self.client.get("/siswa/")
        self.assertEqual(response.status_code, 200)

    def test_siswa_page_uses_roster_template(self):
        response = self.client.get("/siswa/")
        self.assertTemplateUsed(response, "siswa.html")

    def test_siswa_page_shows_title(self):
        response = self.client.get("/siswa/")
        self.assertContains(response, "Data Siswa")

    def test_siswa_url_resolves_to_view(self):
        self.assertEqual(resolve("/siswa/").func, views.siswa)
