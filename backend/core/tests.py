from django.core.management import call_command
from django.test import TestCase
class ApiTests(TestCase):
    def test_search(self):
        call_command("seed")
        r=self.client.get("/api/entries/?q=sirius").json()["results"]
        self.assertEqual(r[0]["name"],"Sirius")
    def test_post_rejected(self):
        self.assertEqual(self.client.post("/api/entries/").status_code,405)
