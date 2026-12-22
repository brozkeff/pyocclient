"""Offline regression tests for the default session request header."""

import unittest
from unittest.mock import patch

import requests

import owncloud


class RequestHeaderTests(unittest.TestCase):
    def test_authenticated_session_has_header_before_capabilities_request(self):
        client = owncloud.Client("https://example.invalid")
        with patch.object(client, "_update_capabilities") as capabilities:
            client.login("user", "password")
        try:
            capabilities.assert_called_once()
            self.assertEqual(client._session.headers["X-Requested-With"], "XMLHttpRequest")
            self.assertEqual(client._session.auth, ("user", "password"))
        finally:
            client.logout()

    def test_public_sessions_send_header_on_requests(self):
        for make_client in (
            lambda: owncloud.Client.from_public_link("https://example.invalid/index.php/s/token", folder_password="password"),
            lambda: self.anonymous_client(),
        ):
            with self.subTest(factory=make_client):
                client = make_client()
                try:
                    response = requests.Response()
                    response.status_code = 200
                    response._content = b"test"
                    with patch.object(client._session, "send", return_value=response) as send:
                        self.assertEqual(client.get_file_contents("/file.txt"), b"test")
                    request = send.call_args.args[0]
                    self.assertEqual(request.headers["X-Requested-With"], "XMLHttpRequest")
                finally:
                    client.logout()

    @staticmethod
    def anonymous_client():
        client = owncloud.Client("https://example.invalid")
        client.anon_login("token", "password")
        return client


if __name__ == "__main__":
    unittest.main()
