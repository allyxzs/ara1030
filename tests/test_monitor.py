import json
import os
import re
import sys
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from monitor_biodiversidade.core import entrada_demo, grafico_svg, monitorar
from monitor_biodiversidade.server import make_handler
from monitor_biodiversidade.web import PAGINA_HTML

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestCore(unittest.TestCase):
    def test_demo_indicators_and_alerts(self):
        res = monitorar(entrada_demo())
        self.assertEqual(len(res["habitats"]), 3)
        by = {h["name"]: h for h in res["habitats"]}
        self.assertGreater(by["Gallery forest"]["shannon"], 1.5)
        self.assertIn("low_richness", by["Degraded pasture"]["alerts"])
        self.assertIn("decline", by["Degraded pasture"]["alerts"])
        self.assertTrue(0 <= res["overallScore"] <= 100)

    def test_single_species(self):
        res = monitorar({"habitats": [{"name": "X", "counts": {"ant": 10}}]})
        h = res["habitats"][0]
        self.assertEqual(h["shannon"], 0.0)
        self.assertIn("dominance", h["alerts"])

    def test_validation(self):
        with self.assertRaises(ValueError):
            monitorar({"habitats": []})
        with self.assertRaises(ValueError):
            monitorar({"habitats": [{"name": "X", "counts": {"ant": -1}}]})

    def test_chart_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("Gallery forest", grafico_svg())


class TestTrilingue(unittest.TestCase):
    def test_page_selector_and_keys(self):
        for s in ['data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage",
                  "Biodiversity Monitor", "Monitor de Biodiversidade", "Monitor de Biodiversidad"]:
            self.assertIn(s, PAGINA_HTML)
        m = re.search(r"const I18N = (.*?);\nconst KEY", PAGINA_HTML, re.S)
        self.assertIsNotNone(m)
        dicts = json.loads(m.group(1))
        self.assertEqual(sorted(dicts), ["en", "es", "pt"])
        for lg in ("pt", "es"):
            self.assertEqual(sorted(dicts[lg]), sorted(dicts["en"]))
            self.assertTrue(all(dicts[lg].values()))

    def test_readmes_link_each_other(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                text = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(link, text)


class TestApi(unittest.TestCase):
    def test_health_demo_post(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler())
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{server.server_address[1]}"
            with urllib.request.urlopen(base + "/api/health") as r:
                health = json.load(r)
            self.assertEqual(health, {"ok": True, "agente": "ara1030", "porta": 10300})
            with urllib.request.urlopen(base + "/api/demo") as r:
                self.assertEqual(len(json.load(r)["habitats"]), 3)
            req = urllib.request.Request(
                base + "/api/monitorar",
                data=json.dumps(entrada_demo()).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req) as r:
                self.assertEqual(r.status, 200)
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
