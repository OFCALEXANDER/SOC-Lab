import json
import threading
import unittest
from http.client import HTTPConnection
from http.server import HTTPServer
from api import Handler


class Contract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Handler)
        cls.worker = threading.Thread(target=cls.server.serve_forever)
        cls.worker.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.worker.join()
        cls.server.server_close()

    def request(self, path, method="GET"):
        conn = HTTPConnection(*self.server.server_address, timeout=3)
        self.addCleanup(conn.close)
        conn.request(method, path)
        return conn.getresponse()

    def test_health(self):
        response = self.request("/health")
        self.assertEqual(response.status, 200)
        self.assertEqual(json.load(response), {"status": "ok"})

    def test_summary(self):
        data = json.load(self.request("/alerts/summary"))
        self.assertEqual(data["total"], 11)
        self.assertEqual(sum(data["counts"].values()), data["total"])

    def test_headers(self):
        response = self.request("/alerts/summary")
        self.assertEqual(response.getheader("Cache-Control"), "no-store")
        self.assertEqual(response.getheader("X-Content-Type-Options"), "nosniff")
        self.assertEqual(response.getheader("Content-Type"), "application/json")

    def test_unknown(self):
        response = self.request("/missing")
        self.assertEqual(response.status, 404)
        self.assertEqual(json.load(response), {"error": "not found"})

    def test_read_only(self):
        self.assertEqual(self.request("/alerts/summary", "POST").status, 501)
