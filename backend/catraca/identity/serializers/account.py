from catraca.identity.schemas.public_account import PublicAccount


def public_account(name: str, role: str) -> PublicAccount:
    return {"name": name, "role": role}
