"""Offline tests for ownCloud directory ZIP endpoint compatibility."""

import unittest
from unittest.mock import MagicMock, mock_open, patch

import owncloud


class DirectoryDownloadTests(unittest.TestCase):
    def test_selects_route_for_server_version(self):
        versions = (
            ("10.16.0-Community", "download.php"),
            ("11.1.0-Community", "download"),
            ("12.0.0", "download"),
            (None, "download.php"),
            ("unknown", "download.php"),
        )
        for version, endpoint in versions:
            with self.subTest(version=version):
                client = owncloud.Client("https://example.invalid")
                client.anon_login("token")
                client._version = version
                response = MagicMock(status_code=200)
                response.iter_content.return_value = [b"zip"]
                with patch.object(client._session, "get", return_value=response) as get:
                    with patch("builtins.open", mock_open()) as opened:
                        self.assertTrue(client.get_directory_as_zip("/test folder", "out.zip"))
                get.assert_called_once_with(
                    "https://example.invalid/index.php/apps/files/ajax/"
                    + endpoint + "?dir=/test%20folder", stream=True,
                )
                opened().write.assert_called_once_with(b"zip")
                client.logout()


if __name__ == "__main__":
    unittest.main()
