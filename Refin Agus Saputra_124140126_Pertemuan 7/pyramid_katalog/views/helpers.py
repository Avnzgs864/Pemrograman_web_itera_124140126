"""Helper kecil yang dipakai bersama oleh view."""


def json_body(request):
    """Mengembalikan body request sebagai objek Python.

    Mengembalikan ``None`` bila body bukan JSON yang valid.
    """
    try:
        return request.json_body
    except ValueError:
        return None


def parse_id(request):
    """Mengambil ``id`` dari matchdict sebagai integer.

    Mengembalikan ``None`` bila tidak ada atau bukan bilangan bulat.
    """
    try:
        return int(request.matchdict.get("id"))
    except (TypeError, ValueError):
        return None


def validation_error_response(request, error):
    """Membentuk response HTTP 400 dari ``marshmallow.ValidationError``."""
    request.response.status = 400
    return {
        "status": "error",
        "message": "Validasi gagal",
        "errors": error.messages,
    }


def service_error_response(request, error):
    """Membentuk response dari ``ServiceError`` sesuai status code-nya."""
    request.response.status = error.status_code
    return {"status": "error", "message": error.message}
