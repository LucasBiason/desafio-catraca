import { Link } from "react-router";
import type { OwnedEvent } from "../routes/events";
import { ButtonLink } from "./button";
import { Panel } from "./panel";

const statusBadge = {
  draft: "border-border bg-muted text-muted-foreground",
  published: "border-success/30 bg-success/10 text-success",
  cancelled: "border-destructive/25 bg-destructive/10 text-destructive",
};

export const statusLabels = { draft: "Rascunho", published: "Publicado", cancelled: "Cancelado" };

const startsAt = new Intl.DateTimeFormat("pt-BR", {
  dateStyle: "short", timeStyle: "short", timeZone: "UTC",
});
const price = new Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL" });

export function OrganizerEventsTable({ events }: { events: OwnedEvent[] }) {
  return <Panel className="mt-6 overflow-hidden">
    <div className="relative w-full overflow-x-auto">
      <table className="w-full min-w-3xl text-left text-sm">
        <caption className="sr-only">Eventos do organizador com status, data, local, lotação, preço e ações</caption>
        <thead className="bg-muted text-muted-foreground">
          <tr className="border-b border-border [&>th]:h-11 [&>th]:px-4 [&>th]:font-semibold">
            <th scope="col">Evento</th>
            <th scope="col">Status</th>
            <th scope="col" className="whitespace-nowrap">Início (UTC)</th>
            <th scope="col">Local</th>
            <th scope="col" className="text-right">Lotação</th>
            <th scope="col" className="text-right">Preço</th>
            <th scope="col" className="sticky right-0 bg-muted text-right">Ações</th>
          </tr>
        </thead>
        <tbody>
          {events.map(event => {
            const details = "/organizer/events/" + event.id;
            const cancelled = event.status === "cancelled";
            const action = cancelled ? "Ver detalhes" : "Editar";
            return <tr key={event.id} className="group border-b border-border last:border-b-0 hover:bg-muted/50 [&>td]:px-4 [&>td]:py-3">
              <th scope="row" className="min-w-36 px-4 py-3 font-semibold wrap-anywhere">
                <Link className="text-link" to={details}>{event.name}</Link>
              </th>
              <td>
                <span className={`inline-flex items-center rounded-full border px-2 py-0.5 text-xs font-medium ${statusBadge[event.status]}`}>
                  {statusLabels[event.status]}
                </span>
              </td>
              <td className="whitespace-nowrap tabular-nums"><time dateTime={event.starts_at}>{startsAt.format(new Date(event.starts_at))}</time></td>
              <td className="min-w-28 wrap-anywhere">{event.location}</td>
              <td className="text-right tabular-nums">{event.capacity}</td>
              <td className="text-right whitespace-nowrap tabular-nums">{price.format(event.price_cents / 100)}</td>
              <td className="sticky right-0 bg-card text-right whitespace-nowrap group-hover:bg-muted">
                <ButtonLink variant="outline" to={cancelled ? details : details + "#editar"} aria-label={action + " · " + event.name}>
                  {action}
                </ButtonLink>
              </td>
            </tr>;
          })}
        </tbody>
      </table>
    </div>
    {events.length === 0 && <p className="px-4 py-8 text-center text-muted-foreground">Nenhum evento cadastrado.</p>}
  </Panel>;
}
