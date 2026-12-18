from catraca.events.serializers.events import EventView
from catraca.organizer.serializers.metrics import EventMetrics


class EventDetail(EventView):
    metrics: EventMetrics
