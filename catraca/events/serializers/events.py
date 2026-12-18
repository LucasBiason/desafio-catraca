from typing import Literal

from catraca.events.serializers.public_event import PublicEvent


class EventView(PublicEvent):
    capacity: int
    status: Literal["draft", "published", "cancelled"]
