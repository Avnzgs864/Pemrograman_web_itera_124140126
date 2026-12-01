"""App factory aplikasi Pyramid ``pyramid_mahasiswa``."""

from pyramid.config import Configurator
from sqlalchemy import engine_from_config
from sqlalchemy.orm import sessionmaker
from zope.sqlalchemy import register


def main(global_config, **settings):
    """Mengembalikan WSGI application Pyramid.

    - Membuat engine SQLAlchemy dari ``sqlalchemy.url`` pada file .ini.
    - Menyediakan ``request.dbsession`` pada setiap request.
    - Mengaktifkan ``pyramid_tm`` agar transaksi commit/rollback otomatis.
    """
    config = Configurator(settings=settings)
    config.include("pyramid_tm")

    engine = engine_from_config(settings, "sqlalchemy.")
    session_factory = sessionmaker(bind=engine)
    # Integrasi sesi dengan transaction manager (pyramid_tm).
    register(session_factory)
    config.registry["dbsession_factory"] = session_factory

    def dbsession(request):
        """Membuat session database untuk request saat ini."""
        return request.registry["dbsession_factory"]()

    config.add_request_method(dbsession, "dbsession", reify=True)

    config.include(".routes")
    config.scan()
    return config.make_wsgi_app()
