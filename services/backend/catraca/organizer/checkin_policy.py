ADMITTED = "Entrada liberada"


def decide_checkin(
    event_status: str, ticket_status: str | None, already_checked: bool
) -> tuple[bool, str]:
    if ticket_status is None:
        return False, "Ingresso inválido para este evento"
    if event_status == "cancelled":
        return False, "Evento cancelado"
    if ticket_status != "confirmed":
        return False, "Ingresso não confirmado"
    if already_checked:
        return False, "Ingresso já utilizado"
    return True, ADMITTED
