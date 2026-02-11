from odoo.tests.common import HttpCase, tagged

@tagged("-at_install", "post_install")
class TestRedcaiHomepage(HttpCase):

    def test_homepage_public_ok(self):
        # visitante sin autenticar
        resp = self.url_open("/")
        self.assertEqual(resp.status_code, 200)

        body = resp.text
        # validaciones de “presencia” para asegurar que es la home RED CAI
        self.assertIn("Red CAI", body)
        self.assertIn("¿Quiénes somos?", body)
        self.assertIn("Ejes estratégicos", body)
        self.assertIn("Conoce nuestros servicios", body)
