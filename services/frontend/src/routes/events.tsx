import { Form, Link, redirect, useActionData, useLoaderData, useNavigation, type ActionFunctionArgs, type LoaderFunctionArgs } from "react-router";
import { Plus } from "lucide-react";
import { OrganizerEventsTable, statusLabels } from "../components/organizer-events-table";
import { Button, ButtonLink } from "../components/button";
import { FormField } from "../components/form-field";
import { Notice, Panel } from "../components/panel";
import { MetricsPanel, type EventMetrics } from "../components/metrics-panel";
import { CancelEventPanel } from "../components/cancel-event-panel";

export type EventOffer = {
  id: string; name: string; starts_at: string; location: string; price_cents: number; available_seats: number;
};
export type OwnedEvent = Omit<EventOffer, "available_seats"> & { capacity: number; status: "draft" | "published" | "cancelled" };
type EventDetailView = OwnedEvent & { metrics: EventMetrics };
const manage = "/organizer/events";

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

type EventIntent = "create" | "edit" | "publish" | "check-in" | "cancel";
type CheckInDecision = { message: string; admitted: boolean };
type EventActionResult =
  | { intent: EventIntent; error: string }
  | ({ intent: "check-in" } & CheckInDecision)
  | { intent: "cancel"; message: string };

export async function eventAction({ params, request }: ActionFunctionArgs): Promise<Response | EventActionResult> {
  const form = await request.formData();
  const { csrf } = await eventRead<{ csrf: string }>("/identity/csrf", request.signal);
  const fields = new URLSearchParams({ csrf });
  const requested = form.get("intent");
  const intent: EventIntent = !params.eventId ? "create" :
    requested === "publish" || requested === "check-in" || requested === "cancel" ? requested : "edit";

  if (intent === "create" || intent === "edit") {
    for (const key of ["name", "location", "capacity", "price"]) fields.set(key, String(form.get(key) ?? ""));
    fields.set("starts_at", String(form.get("starts_at")) + "Z");
  } else if (intent === "check-in") {
    fields.set("code", String(form.get("code") ?? ""));
  }

  const path = params.eventId ? manage + "/" + params.eventId + "/" + intent : manage;
  const response = await fetch("/api" + path, { method: "POST", body: fields, signal: request.signal });
  if (response.status === 401) throw redirect("/login");
  if (!response.ok) {
    const payload = await response.json().catch(() => null);
    return { intent, error: typeof payload?.detail === "string" ? payload.detail : "Não foi possível concluir a operação." };
  }
  if (intent === "check-in") {
    const result: CheckInDecision = await response.json();
    return { intent, ...result };
  }
  if (intent === "cancel") {
    const result: { message: string } = await response.json();
    return { intent, ...result };
  }
  if (intent === "edit") return redirect(manage);
  const event: OwnedEvent = await response.json();
  return redirect(manage + "/" + event.id);
}

function EventFields({ event }: { event?: OwnedEvent }) {
  const pending = useNavigation().state !== "idle";
  const result = useActionData<EventActionResult>();
  const initial = event ? new Date(event.starts_at).toISOString().replace(/Z$/, "") : "";
  return <Form method="post" className="grid gap-4">
    <FormField name="name" label="Nome do evento" defaultValue={event?.name} required />
    <FormField name="starts_at" label="Início (UTC)" type="datetime-local" step="any" defaultValue={initial} required />
    <FormField name="location" label="Local" defaultValue={event?.location} required />
    <FormField name="capacity" label="Lotação" type="number" min="1" step="1" defaultValue={event?.capacity} required />
    <FormField name="price" label="Preço (R$)" type="number" min="0.01" step="0.01" defaultValue={event ? (event.price_cents / 100).toFixed(2) : ""} required />
    {result && (result.intent === "create" || result.intent === "edit") && "error" in result &&
      <Notice tone="error">{result.error}</Notice>}
    <Button type="submit" disabled={pending}>{event ? "Salvar alterações" : "Criar rascunho"}</Button>
  </Form>;
}

export function EventsPage() {
  const events = useLoaderData<OwnedEvent[]>();
  return <section>
    <header className="flex flex-wrap items-center justify-between gap-3">
      <h1 id="page-title" tabIndex={-1} className="text-3xl font-bold tracking-tight">Meus eventos</h1>
      <ButtonLink to={manage + "/new"}><Plus size={18} aria-hidden="true" />Novo evento</ButtonLink>
    </header>
    <OrganizerEventsTable events={events} />
  </section>;
}

export function NewEventPage() {
  return <section className="mx-auto max-w-3xl">
    <Link className="text-link" to={manage}>Meus eventos</Link>
    <h1 id="page-title" tabIndex={-1} className="mt-4 text-3xl font-bold tracking-tight">Novo evento</h1>
    <Panel className="mt-6 p-5 sm:p-7"><EventFields /></Panel>
  </section>;
}

function CheckInPanel({ result, busy }: { result?: EventActionResult; busy: boolean }) {
  const feedback = result?.intent === "check-in" ? result : undefined;
  return (
    <Panel className="mt-6 p-5">
      <h2 className="mb-4 text-xl font-bold tracking-tight">Check-in</h2>
      <Form method="post" className="grid gap-4" aria-busy={busy}>
        <input type="hidden" name="intent" value="check-in" />
        <FormField name="code" label="Código do ingresso" autoComplete="off" required />
        {feedback && ("error" in feedback
          ? <Notice tone="error">{feedback.error}</Notice>
          : <Notice tone={feedback.admitted ? "success" : "error"}>{feedback.message}</Notice>)}
        <Button type="submit" disabled={busy}>Validar entrada</Button>
      </Form>
    </Panel>
  );
}

export function EventDetail() {
  const event = useLoaderData<EventDetailView>();
  const busy = useNavigation().state !== "idle";
  const result = useActionData<EventActionResult>();
  return <section className="mx-auto max-w-3xl">
    <Link className="underline" to={manage}>Meus eventos</Link>
    <h1 id="page-title" tabIndex={-1} className="mt-4 break-words text-3xl font-bold">{event.name}</h1>
    <p className="mt-2 text-muted-foreground">{statusLabels[event.status]}</p>
    {result?.intent === "cancel" && "message" in result &&
      <div className="mt-4"><Notice tone="success">{result.message}</Notice></div>}
    <MetricsPanel metrics={event.metrics} />
    {event.status !== "draft" && <CheckInPanel result={result} busy={busy} />}
    {event.status === "draft" && <Form method="post" className="mt-5">
      {result?.intent === "publish" && "error" in result && <div className="mb-3"><Notice tone="error">{result.error}</Notice></div>}
      <Button type="submit" name="intent" value="publish" disabled={busy}>Publicar evento</Button>
    </Form>}
    {event.status !== "cancelled" && <Panel className="mt-6 p-5"><h2 id="editar" tabIndex={-1} className="mb-5 text-xl font-bold">Editar evento</h2><EventFields key={event.id + event.starts_at} event={event} /></Panel>}
    {event.status === "published" &&
      <CancelEventPanel busy={busy} error={result?.intent === "cancel" && "error" in result ? result.error : undefined} />}
  </section>;
}
