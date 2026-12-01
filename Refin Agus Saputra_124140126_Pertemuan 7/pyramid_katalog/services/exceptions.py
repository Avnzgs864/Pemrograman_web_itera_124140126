"""Exception khusus untuk kesalahan aturan bisnis di service layer."""


class ServiceError(Exception):
    """Kesalahan logika bisnis yang dipetakan ke status HTTP tertentu."""

    def __init__(self, message, status_code=400):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


class NotFoundError(ServiceError):
    """Data yang diminta tidak ditemukan (HTTP 404)."""

    def __init__(self, message="Data tidak ditemukan"):
        super().__init__(message, status_code=404)
