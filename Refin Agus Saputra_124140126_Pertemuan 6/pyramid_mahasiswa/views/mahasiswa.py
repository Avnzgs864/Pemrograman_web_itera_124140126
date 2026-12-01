"""View CRUD RESTful untuk resource **Mahasiswa** (acuan/referensi).

Endpoint:
- GET    /api/mahasiswa        -> daftar seluruh mahasiswa
- GET    /api/mahasiswa/{id}   -> detail satu mahasiswa (404 bila tidak ada)
- POST   /api/mahasiswa        -> tambah data (400 bila field wajib kurang)
- PUT    /api/mahasiswa/{id}   -> perbarui data (404 bila tidak ada)
- DELETE /api/mahasiswa/{id}   -> hapus data (404 bila tidak ada)
"""

from pyramid.view import view_config

from ..models.mahasiswa import Mahasiswa

REQUIRED_FIELDS = ("nim", "nama", "jurusan", "angkatan")


def _json_body(request):
    """Mengambil body JSON; mengembalikan None bila tidak valid."""
    try:
        data = request.json_body
    except ValueError:
        return None
    return data if isinstance(data, dict) else None


def _positive_int(value):
    """Mengubah value menjadi int > 0, atau None bila tidak valid."""
    try:
        number = int(value)
    except (TypeError, ValueError):
        return None
    return number if number > 0 else None


def _error(request, status, message, **extra):
    """Membentuk respons error JSON dengan status code tertentu."""
    request.response.status = status
    payload = {"status": "error", "message": message}
    payload.update(extra)
    return payload


def _get_item(request):
    """Mengambil objek Mahasiswa dari path ``{id}`` (None bila tidak ada)."""
    try:
        item_id = int(request.matchdict.get("id"))
    except (TypeError, ValueError):
        return None
    return request.dbsession.get(Mahasiswa, item_id)


@view_config(route_name="mahasiswa_list", renderer="json")
def list_mahasiswa(request):
    """GET /api/mahasiswa -> seluruh daftar mahasiswa."""
    items = request.dbsession.query(Mahasiswa).order_by(Mahasiswa.id).all()
    return {
        "status": "success",
        "count": len(items),
        "data": [item.to_dict() for item in items],
    }


@view_config(route_name="mahasiswa_detail", renderer="json")
def detail_mahasiswa(request):
    """GET /api/mahasiswa/{id} -> detail mahasiswa."""
    item = _get_item(request)
    if item is None:
        return _error(request, 404, "Mahasiswa tidak ditemukan")
    return {"status": "success", "data": item.to_dict()}


@view_config(route_name="mahasiswa_create", renderer="json")
def create_mahasiswa(request):
    """POST /api/mahasiswa -> menambah mahasiswa baru."""
    data = _json_body(request)
    if data is None:
        return _error(request, 400, "Body request harus berupa JSON object yang valid")

    missing = [field for field in REQUIRED_FIELDS if str(data.get(field, "")).strip() == ""]
    if missing:
        return _error(
            request,
            400,
            "Field wajib tidak lengkap",
            missing_fields=missing,
        )

    angkatan = _positive_int(data.get("angkatan"))
    if angkatan is None:
        return _error(request, 400, "angkatan harus berupa bilangan bulat lebih dari 0")

    nim = str(data["nim"]).strip()
    existing = (
        request.dbsession.query(Mahasiswa)
        .filter(Mahasiswa.nim == nim)
        .first()
    )
    if existing is not None:
        return _error(request, 400, f"nim '{nim}' sudah terdaftar")

    item = Mahasiswa(
        nim=nim,
        nama=str(data["nama"]).strip(),
        jurusan=str(data["jurusan"]).strip(),
        angkatan=angkatan,
    )
    request.dbsession.add(item)
    request.dbsession.flush()

    request.response.status = 200
    return {
        "status": "success",
        "message": "Mahasiswa berhasil ditambahkan",
        "data": item.to_dict(),
    }


@view_config(route_name="mahasiswa_update", renderer="json")
def update_mahasiswa(request):
    """PUT /api/mahasiswa/{id} -> memperbarui data mahasiswa."""
    item = _get_item(request)
    if item is None:
        return _error(request, 404, "Mahasiswa tidak ditemukan")

    data = _json_body(request)
    if data is None:
        return _error(request, 400, "Body request harus berupa JSON object yang valid")

    if "nim" in data:
        nim = str(data["nim"]).strip()
        if nim == "":
            return _error(request, 400, "nim tidak boleh kosong")
        duplicate = (
            request.dbsession.query(Mahasiswa)
            .filter(Mahasiswa.nim == nim, Mahasiswa.id != item.id)
            .first()
        )
        if duplicate is not None:
            return _error(request, 400, f"nim '{nim}' sudah terdaftar")
        item.nim = nim

    if "nama" in data:
        nama = str(data["nama"]).strip()
        if nama == "":
            return _error(request, 400, "nama tidak boleh kosong")
        item.nama = nama

    if "jurusan" in data:
        jurusan = str(data["jurusan"]).strip()
        if jurusan == "":
            return _error(request, 400, "jurusan tidak boleh kosong")
        item.jurusan = jurusan

    if "angkatan" in data:
        angkatan = _positive_int(data["angkatan"])
        if angkatan is None:
            return _error(request, 400, "angkatan harus berupa bilangan bulat lebih dari 0")
        item.angkatan = angkatan

    request.dbsession.flush()
    return {
        "status": "success",
        "message": "Mahasiswa berhasil diperbarui",
        "data": item.to_dict(),
    }


@view_config(route_name="mahasiswa_delete", renderer="json")
def delete_mahasiswa(request):
    """DELETE /api/mahasiswa/{id} -> menghapus mahasiswa."""
    item = _get_item(request)
    if item is None:
        return _error(request, 404, "Mahasiswa tidak ditemukan")

    deleted = item.to_dict()
    request.dbsession.delete(item)
    return {
        "status": "success",
        "message": "Mahasiswa berhasil dihapus",
        "data": deleted,
    }
