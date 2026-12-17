"""Exception domain untuk service layer."""


class NotFoundError(Exception):
    """Resource yang diminta tidak ditemukan."""


class ConflictError(Exception):
    """Operasi bentrok dengan aturan bisnis/data yang sudah ada."""
