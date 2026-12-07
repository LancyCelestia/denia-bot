import os
import stat

from media_parser.core.config import ensure_shared_cache_dir


def test_shared_cache_dir_is_traversable(tmp_path):
    cache = tmp_path / 'cache'
    cache.mkdir()
    os.chmod(cache, 0o700)
    ensure_shared_cache_dir(cache, '/app/data/parser-cache')
    if os.name != 'nt':
        assert stat.S_IMODE(cache.stat().st_mode) == 0o755


def test_shared_cache_dir_is_created_traversable(tmp_path):
    cache = tmp_path / 'new-cache'
    ensure_shared_cache_dir(cache, '/app/data/parser-cache')
    assert cache.is_dir()
    if os.name != 'nt':
        assert stat.S_IMODE(cache.stat().st_mode) == 0o755


def test_local_cache_dir_is_not_forced_traversable(tmp_path):
    cache = tmp_path / 'local-cache'
    cache.mkdir()
    os.chmod(cache, 0o700)
    ensure_shared_cache_dir(cache, None)
    if os.name != 'nt':
        assert stat.S_IMODE(cache.stat().st_mode) == 0o700
