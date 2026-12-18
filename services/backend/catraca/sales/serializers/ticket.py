from catraca.sales.models.ticket import Ticket


def receipt(ticket: Ticket):
    return {"ticketId": str(ticket.id), "code": ticket.code, "status": ticket.status}


def public_ticket(ticket: Ticket):
    return {
        **receipt(ticket),
        "eventId": str(ticket.event_id),
        "checkedIn": ticket.checked_in_at is not None,
    }
