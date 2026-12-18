import { Check } from "lucide-react";

export function TicketArt() {
  return (
    <div className="ticket-art" aria-hidden="true">
      <div className="ticket-outline" />
      <div className="ticket-face">
        <div className="ticket-stub" />
        <div className="ticket-mark"><Check strokeWidth={2.6} /></div>
        <div className="ticket-bars" />
      </div>
    </div>
  );
}
