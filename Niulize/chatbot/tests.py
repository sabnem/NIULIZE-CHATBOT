from django.test import Client, SimpleTestCase


class PageRenderingTests(SimpleTestCase):
    def setUp(self):
        self.client = Client()

    def test_home_page_renders_branded_landing_content(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Niulize Chat")
        self.assertContains(response, "Ask freely.")
        self.assertContains(response, "Start a conversation")

    def test_auth_pages_render_shared_header_and_auth_cards(self):
        for path, heading in (("/login/", "Welcome back"), ("/register/", "Create your account")):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, "Niulize Chat")
                self.assertContains(response, heading)
