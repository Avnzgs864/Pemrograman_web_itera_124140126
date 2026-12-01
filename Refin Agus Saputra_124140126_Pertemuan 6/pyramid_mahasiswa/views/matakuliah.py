"""View CRUD RESTful untuk resource **Matakuliah**.

Endpoint:
- GET    /api/matakuliah        -> daftar seluruh mata kuliah
- GET    /api/matakuliah/{id}   -> detail satu mata kuliah (404 bila tidak ada)
- POST   /api/matakuliah        -> tambah data (400 bila field wajib kurang)
- PUT    /api/matakuliah/{id}   -> perbarui data (404 bila tidak ada)
- DELETE /api/matakuliah/{id}   -> hapus data (404 bila tidak ada)
"""

from pyramid.view import view_config

from ..models.matakuliah import Matakuliah

REQUIRED_FIELDS = ("kode_mk", "nama_mk", "sks", "semester")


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
    """Mengambil objek Matakuliah dari path ``{id}`` (None bila tidak ada)."""
    try:
        item_id = int(request.matchdict.get("id"))
    except (TypeError, ValueError):
        return None
    return request.dbsession.get(Matakuliah, item_id)


@view_config(route_name="matakuliah_list", renderer="json")
def list_matakuliah(request):
    """GET /api/matakuliah -> seluruh daftar mata kuliah."""
    items = request.dbsession.query(Matakuliah).order_by(Matakuliah.id).all()
    return {
        "status": "success",
        "count": len(items),
        "data": [item.to_dict() for item in items],
    }


@view_config(route_name="matakuliah_detail", renderer="json")
def detail_matakuliah(request):
    """GET /api/matakuliah/{id} -> detail mata kuliah."""
    item = _get_item(request)
    if item is None:
        return _error(request, 404, "Matakuliah tidak ditemukan")
    return {"status": "success", "data": item.to_dict()}


@view_config(route_name="matakuliah_create", renderer="json")
def create_matakuliah(request):
    """POST /api/matakuliah -> menambah mata kuliah baru."""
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

    sks = _positive_int(data.get("sks"))
    semester = _positive_int(data.get("semester"))
    if sks is None:
        return _error(request, 400, "sks harus berupa bilangan bulat lebih dari 0")
    if semester is None:
        return _error(request, 400, "semester harus berupa bilangan bulat lebih dari 0")

    kode_mk = str(data["kode_mk"]).strip()
    existing = (
        request.dbsession.query(Matakuliah)
        .filter(Matakuliah.kode_mk == kode_mk)
        .first()
    )
    if existing is not None:
        return _error(request, 400, f"kode_mk '{kode_mk}' sudah terdaftar")

    item = Matakuliah(
        kode_mk=kode_mk,
        nama_mk=str(data["nama_mk"]).strip(),
        sks=sks,
        semester=semester,
    )
    request.dbsession.add(item)
    request.dbsession.flush()

    request.response.status = 200
    return {
        "status": "success",
        "message": "Matakuliah berhasil ditambahkan",
        "data": item.to_dict(),
    }


@view_config(route_name="matakuliah_update", renderer="json")
def update_matakuliah(request):
    """PUT /api/matakuliah/{id} -> memperbarui data mata kuliah."""
    item = _get_item(request)
    if item is None:
        return _error(request, 404, "Matakuliah tidak ditemukan")

    data = _json_body(request)
    if data is None:
        return _error(request, 400, "Body request harus berupa JSON object yang valid")

    if "kode_mk" in data:
        kode_mk = str(data["kode_mk"]).strip()
        if kode_mk == "":
            return _error(request, 400, "kode_mk tidak boleh kosong")
        duplicate = (
            request.dbsession.query(Matakuliah)
            .filter(Matakuliah.kode_mk == kode_mk, Matakuliah.id != item.id)
            .first()
        )
        if duplicate is not None:
            return _error(request, 400, f"kode_mk '{kode_mk}' sudah terdaftar")
        item.kode_mk = kode_mk

    if "nama_mk" in data:
        nama_mk = str(data["nama_mk"]).strip()
        if nama_mk == "":
            return _error(request, 400, "nama_mk tidak boleh kosong")
        item.nama_mk = nama_mk

    if "sks" in data:
        sks = _positive_int(data["sks"])
        if sks is None:
            return _error(request, 400, "sks harus berupa bilangan bulat lebih dari 0")
        item.sks = sks

    if "semester" in data:
        semester = _positive_int(data["semester"])
        if semester is None:
            return _error(request, 400, "semester harus berupa bilangan bulat lebih dari 0")
        item.semester = semester

    request.dbsession.flush()
    return {
        "status": "success",
        "message": "Matakuliah berhasil diperbarui",
        "data": item.to_dict(),
    }


@view_config(route_name="matakuliah_delete", renderer="json")
def delete_matakuliah(request):
    """DELETE /api/matakuliah/{id} -> menghapus mata kuliah."""
    item = _get_item(request)
    if item is None:
        return _error(request, 404, "Matakuliah tidak ditemukan")

    deleted = item.to_dict()
    request.dbsession.delete(item)
    return {
        "status": "success",
        "message": "Matakuliah berhasil dihapus",
        "data": deleted,
    }
