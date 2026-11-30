import socket
import unittest
from unittest.mock import patch
from netprobe.subnet import describe
from netprobe.dns import resolve
from netprobe.tcp import probe

class NetworkTests(unittest.TestCase):
    def test_subnet(self):
        result = describe("192.0.2.42/24")
        self.assertEqual(result["network"], "192.0.2.0")
        self.assertEqual(result["addresses"], 256)
        self.assertEqual(result["prefix"], 24)
        self.assertEqual(describe("2001:db8::/64")["version"], 6)

    def test_dns(self):
        record = (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("192.0.2.1", 0))
        with patch("netprobe.dns.socket.getaddrinfo", return_value=[record, record]):
            self.assertEqual(resolve("example.test"), ["192.0.2.1"])

    def test_local_tcp(self):
        with socket.socket() as server:
            server.bind(("127.0.0.1", 0))
            server.listen()
            self.assertTrue(probe("127.0.0.1", server.getsockname()[1])["reachable"])

    def test_invalid_port(self):
        with self.assertRaises(ValueError):
            probe("127.0.0.1", 0)

    def test_tcp_failure(self):
        with patch("netprobe.tcp.socket.create_connection", side_effect=ConnectionRefusedError):
            self.assertFalse(probe("127.0.0.1", 8080)["reachable"])

if __name__ == "__main__":
    unittest.main()
