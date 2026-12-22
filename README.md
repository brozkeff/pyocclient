# pyocclient 0.6 Brozkeff maintenance fork

This is an unofficial maintenance fork of `pyocclient` 0.6, the Python
client library for ownCloud. The distribution name remains `pyocclient` and
the import package remains `owncloud`.

The fork starts from the last official 0.6 source release and applies small
compatibility fixes for current Python packaging tools and Python 3 runtimes.
It is intended for direct installation from Git rather than publication to
PyPI.

## Install

Install the latest maintenance revision, pinned to its commit, with `uv`:

```bash
uv add "pyocclient @ git+https://github.com/brozkeff/pyocclient.git@de5832044712b41ca11029521eca3eceaf5985a0"
```

With `pip`:

```bash
pip install "pyocclient @ git+https://github.com/brozkeff/pyocclient.git@de5832044712b41ca11029521eca3eceaf5985a0"
```

The commit hash pins a reproducible snapshot.

## Usage

Existing code should continue to import `owncloud`:

```python
import owncloud

oc = owncloud.Client("https://cloud.example.com/owncloud")
oc.login("user", "password")
```

## Versioning

Fork builds use PEP 440 local versions based on upstream `0.6`:

```text
0.6+brozkeff.YYYYMMDD.sha.UPSTREAMHASH.rREVISION
```

Example:

```text
0.6+brozkeff.20261222.sha.a33ddcbb.r3
```

This keeps the fork clearly tied to the official 0.6 release while allowing
multiple non-maintainer updates.

The `sha.a33ddcbb` component identifies the upstream source archive's SHA256
prefix, not a Git commit in this fork. It stays the same while the upstream
baseline stays the same. The date identifies the fork revision; committing or
pushing it later does not change the package version automatically.

Version tags can mark stable snapshots using `v` followed by the package version.
A tag must exist on GitHub before it can be used as an installation suffix.
GitHub Releases are optional; Git installation needs only a commit or tag.

## Upstream Provenance

The official upstream source is recorded in `source/upstream/pypi-url.txt`.
The current fork baseline is:

- Project: <https://pypi.org/project/pyocclient/>
- Source: <https://files.pythonhosted.org/packages/1f/ce/c60f248822f4a4cc922a2766714e884a2eced5d8fc06a26ffe875ae1de09/pyocclient-0.6.tar.gz>
- Version: `0.6`
- Release date: 2020-09-17
- SHA256 prefix used in fork version: `a33ddcbb`

## Maintenance Changes

- Add `pyproject.toml` with PEP 517 build metadata so modern `pip` and `uv`
  do not fall back to legacy `setup.py bdist_wheel`.
- Fix Python 3.12 invalid escape `SyntaxWarning` messages in docstrings.
- Declare this fork as Python 3-only maintenance metadata.
- Fix error-body inspection for integer status codes and Python 3 OCS responses.
- Send the `X-Requested-With` header for authenticated and public-link
  sessions, including public WebDAV access on ownCloud 11.
- Select the directory ZIP download route by server version: ownCloud 11 and
  newer use the extensionless route, while older versions retain `.php`.

The original integration tests require a configured live ownCloud instance.
For local compatibility checks, build the package and verify import:

```bash
uv build
uv run python -m compileall owncloud
uv run python -c "import importlib.metadata as m; import owncloud; print(m.version('pyocclient'))"
uv run --no-project --with requests --with six python -m unittest discover -s tests -v
```

