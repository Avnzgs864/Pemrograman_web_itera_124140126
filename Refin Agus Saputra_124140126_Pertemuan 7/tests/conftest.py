"""Konfigurasi pytest: aplikasi uji dengan database SQLite sementara."""

import pytest
from sqlalchemy import create_engine
from webtest import TestApp

from pyramid_katalog import main
from pyramid_katalog.models import Base


@pytest.fixture()
def app(tmp_path, monkeypatch):
    """Membuat aplikasi Pyramid + database SQLite sementara per-test.

    ``DATABASE_URL`` di-set sebelum ``main()`` dipanggil agar file ``.env``
    milik proyek tidak dipakai saat pengujian.
    """
    db_url = "sqlite:///" + (tmp_path / "test.sqlite").as_posix()
    monkeypatch.setenv("DATABASE_URL", db_url)

    application = main({}, **{"sqlalchemy.url": db_url})

    engine = create_engine(db_url)
    Base.metadata.create_all(engine)

    test_app = TestApp(application)
    yield test_app

    engine.dispose()
