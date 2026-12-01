"""Model ORM untuk data mahasiswa (acuan/referensi modul)."""

from sqlalchemy import Column, Integer, Text

from .meta import Base


class Mahasiswa(Base):
    """Tabel ``mahasiswa``."""

    __tablename__ = "mahasiswa"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nim = Column(Text, unique=True, nullable=False)
    nama = Column(Text, nullable=False)
    jurusan = Column(Text, nullable=False)
    angkatan = Column(Integer, nullable=False)

    def to_dict(self):
        """Serialisasi objek menjadi dictionary siap-JSON."""
        return {
            "id": self.id,
            "nim": self.nim,
            "nama": self.nama,
            "jurusan": self.jurusan,
            "angkatan": self.angkatan,
        }

    def __repr__(self):  # pragma: no cover - bantuan debugging
        return f"<Mahasiswa(id={self.id}, nim={self.nim!r})>"
