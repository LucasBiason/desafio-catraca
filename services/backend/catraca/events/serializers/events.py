from typing import Literal

from catraca.events.serializers.public_event import EventFields


class EventView(EventFields):
    capacity: int
    status: Literal["draft", "published", "cancelled"]
