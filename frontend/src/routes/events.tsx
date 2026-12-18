import { Form, Link, redirect, useActionData, useLoaderData, useNavigation, type ActionFunctionArgs, type LoaderFunctionArgs } from "react-router";
import { Button } from "../components/button";
import { FormField } from "../components/form-field";
import { Notice, Panel } from "../components/panel";
import { MetricsPanel, type EventMetrics } from "../components/metrics-panel";

export type EventOffer = {
  id: string; name: string; starts_at: string; location: string; price_cents: number; available_seats: number;
};
type OwnedEvent = Omit<EventOffer, "available_seats"> & { capacity: number; status: "draft" | "published" | "cancelled" };
type EventDetailView = OwnedEvent & { metrics: EventMetrics };
const manage = "/organizer/events";
const statuses = { draft: "Rascunho", published: "Publicado", cancelled: "Cancelado" };

export async function eventRead<T>(path: string, signal: AbortSignal): Promise<T> {
  const response = await fetch("/api" + path, { signal, cache: "no-store" });
  if (response.status === 401) throw redirect("/login");
  if (!response.ok) throw new Response(null, { status: response.status });
  return response.json();
}

export function eventsLoader({ params, request }: LoaderFunctionArgs) {
  if (params.eventId) return eventRead<EventDetailView>(manage + "/" + params.eventId, request.signal);
  return eventRead<OwnedEvent[]>(manage, request.signal);
}

export async function eventAction({ params, request }: ActionFunctionArgs) {
  const form = await request.formData();
  const { csrf } = await eventRead<{ csrf: string }>("/identity/csrf", request.signal);
  const fields = new URLSearchParams({ csrf });
  const publishing = params.eventId && form.get("intent") === "publish";
  if (!publishing) {
    for (const key of ["name", "location", "capacity", "price"]) fields.set(key, String(form.get(key) ?? ""));
    fields.set("starts_at", String(form.get("starts_at")) + "Z");
  }
  const path = params.eventId ? manage + "/" + params.eventId + (publishing ? "/publish" : "/edit") : manage;
  const response = await fetch("/api" + path, { method: "POST", body: fields, signal: request.signal });
  if (response.status === 401) throw redirect("/login");
  if (!response.ok) {
    const payload = await response.json().catch(() => null);
    return { error: typeof payload?.detail === "string" ? payload.detail : "Não foi possível salvar o evento." };
  }
  const event: OwnedEvent = await response.json();
  return redirect(manage + "/" + event.id);
}

function EventFields({ event }: { event?: OwnedEvent }) {
  const pending = useNavigation().state !== "idle";
  const result = useActionData<typeof eventAction>();
  const initial = event ? new Date(event.starts_at).toISOString().replace(/Z$/, "") : "";
  return <Form method="post" className="grid gap-4">
    <FormField name="name" label="Nome do evento" defaultValue={event?.name} required />
    <FormField name="starts_at" label="Início (UTC)" type="datetime-local" step="any" defaultValue={initial} required />
    <FormField name="location" label="Local" defaultValue={event?.location} required />
    <FormField name="capacity" label="Lotação" type="number" min="1" step="1" defaultValue={event?.capacity} required />
    <FormField name="price" label="Preço (R$)" type="number" min="0.01" step="0.01" defaultValue={event ? (event.price_cents / 100).toFixed(2) : ""} required />
    {result?.error && <Notice tone="error">{result.error}</Notice>}
    <Button type="submit" disabled={pending}>{event ? "Salvar alterações" : "Criar rascunho"}</Button>
  </Form>;
}

export function EventsPage() {
  const events = useLoaderData<OwnedEvent[]>();
  return <section className="mx-auto max-w-3xl">
    <h1 id="page-title" tabIndex={-1} className="text-3xl font-bold">Meus eventos</h1>
    <Panel className="mt-6 p-5">
      {events.length ? <ul className="grid gap-3">{events.map(event => <li key={event.id}>
        <Link className="font-semibold underline" to={manage + "/" + event.id}>{event.name}</Link> · {statuses[event.status]}
      </li>)}</ul> : <p>Nenhum evento cadastrado.</p>}
    </Panel>
    <Panel className="mt-6 p-5"><h2 className="mb-5 text-xl font-bold">Novo evento</h2><EventFields /></Panel>
  </section>;
}

export function EventDetail() {
  const event = useLoaderData<EventDetailView>();
  const busy = useNavigation().state !== "idle";
  return <section className="mx-auto max-w-3xl">
    <Link className="underline" to={manage}>Meus eventos</Link>
    <h1 id="page-title" tabIndex={-1} className="mt-4 text-3xl font-bold">{event.name}</h1>
    <p className="mt-2 text-muted-foreground">{statuses[event.status]}</p>
    <MetricsPanel metrics={event.metrics} />
    {event.status === "draft" && <Form method="post" className="mt-5">
      <Button type="submit" name="intent" value="publish" disabled={busy}>Publicar evento</Button>
    </Form>}
    {event.status !== "cancelled" && <Panel className="mt-6 p-5"><h2 className="mb-5 text-xl font-bold">Editar evento</h2><EventFields key={event.id + event.starts_at} event={event} /></Panel>}
  </section>;
}
