# Directory ZIP download route on ownCloud 11

On Babylon 2 ownCloud 11.1.0 Community, the historical
`index.php/apps/files/ajax/download.php` route redirected rather than returning
a ZIP. The equivalent `index.php/apps/files/ajax/download` route returned a
valid ZIP containing the test data.

The client now selects the extensionless route for version 11 and later, using
the server version obtained when logging in. It retains `download.php` for
version 10 and earlier or when the version is unavailable or unrecognised.
The version 10 choice is covered by offline tests; it has not been tested
against production.
