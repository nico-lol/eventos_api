from rest_framework.test import APITestCase

from .models import Evento


class ApiTests(APITestCase):
    def setUp(self):
        self.evento = Evento.objects.create(
            nombre="Feria",
            lugar="X",
            valor=1000,
            cupos=3,
        )

    def test_lista_eventos(self):
        response = self.client.get("/api/eventos/")
        self.assertEqual(response.status_code, 200)

    def test_crea_inscripcion(self):
        datos = {
            "evento": self.evento.pk,
            "nombre": "Ana",
            "correo": "ana@correo.cl",
            "cantidad": 2,
        }
        response = self.client.post(
            "/api/inscripciones/",
            datos,
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertNotIn("correo", response.data)

    def test_rechaza_sin_cupos(self):
        datos = {
            "evento": self.evento.pk,
            "nombre": "Ana",
            "correo": "ana@correo.cl",
            "cantidad": 4,
        }
        response = self.client.post(
            "/api/inscripciones/",
            datos,
            format="json",
        )
        self.assertEqual(response.status_code, 400)

    def test_no_permite_eliminar(self):
        response = self.client.delete("/api/eventos/")
        self.assertEqual(response.status_code, 405)