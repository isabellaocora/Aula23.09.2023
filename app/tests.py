import os

from django.test import SimpleTestCase
from django.urls import resolve, reverse

from app import views


class IndexViewTests(SimpleTestCase):
    def test_index_status_code(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)

    def test_index_uses_index_template(self):
        response = self.client.get(reverse("index"))
        self.assertTemplateUsed(response, "index.html")

    def test_index_url_resolves_to_index_view(self):
        self.assertEqual(resolve("/").func, views.index)


class OutrasPaginasViewTests(SimpleTestCase):
    def test_contato_uses_contato_template(self):
        response = self.client.get(reverse("pagina", args=["contato"]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "contato.html")

    def test_sobre_uses_sobre_template(self):
        response = self.client.get(reverse("pagina", args=["sobre"]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "sobre.html")

    def test_pedidos_uses_pedidos_template(self):
        response = self.client.get(reverse("pagina", args=["pedidos"]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "pedidos.html")

    def test_pedidos_context_values(self):
        response = self.client.get(reverse("pagina", args=["pedidos"]))
        self.assertEqual(response.context["titulo_card"], "Murilo ")
        self.assertEqual(response.context["descricao"], "Murilândia")

    def test_pedidos_context_lists_static_images(self):
        response = self.client.get(reverse("pagina", args=["pedidos"]))
        expected = os.listdir("app/static")
        self.assertEqual(response.context["imagens"], expected)

    def test_unknown_argument_falls_back_to_index_template(self):
        response = self.client.get(reverse("pagina", args=["qualquer"]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "index.html")

    def test_pagina_url_resolves_to_outraspaginas_view(self):
        self.assertEqual(resolve("/contato").func, views.outraspaginas)
