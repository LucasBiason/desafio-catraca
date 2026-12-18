import { useEffect } from "react";
import { Form, redirect, useLoaderData, useNavigation, useRevalidator, type ActionFunctionArgs, type LoaderFunctionArgs } from "react-router";
import { Button } from "../components/button";
import { FormField } from "../components/form-field";
import { Panel } from "../components/panel";
import { authPath, eventDestination } from "../event-navigation";
import { eventRead } from "./events";

const states = { pending: "Pendente", confirmed: "Confirmado", declined: "Recusado", cancelled: "Cancelado", refunded: "Estornado" };
type Ticket = { ticketId: string; code: string; eventName: string; status: keyof typeof states };

export function ticketsLoader({ request }: LoaderFunctionArgs) {
  return eventRead<Ticket[]>("/me/tickets", request.signal);
}

export async function purchaseAction({ request, params }: ActionFunctionArgs) {
  const destination = eventDestination("/events/" + params.eventId);
  if (!destination) throw new Response(null, { status: 404 });
  const form = await request.formData();
  const { csrf } = await eventRead<{csrf: string}>("/identity/csrf", request.signal);
  const fields = new URLSearchParams({ csrf, cardNumber: String(form.get("cardNumber") ?? "") });
  const response = await fetch("/api" + destination + "/purchases", {
    method: "POST", body: fields, signal: request.signal,
  });
  if (response.status === 401) throw redirect(authPath("/login", destination));
  if (!response.ok) {
    const body = await response.json().catch(() => null);
    return { error: typeof body?.detail === "string" ? body.detail : "Não foi possível comprar o ingresso." };
  }
  return redirect("/me/tickets");
}

export function PurchaseForm() {
  const pending = useNavigation().state !== "idle";
  return <Form method="post" className="mt-4 grid gap-3">
    <FormField label="Cartão fictício (16 dígitos)" name="cardNumber" type="text" inputMode="numeric" autoComplete="off" pattern="[0-9]{16}" maxLength={16} required />
    <Button type="submit" disabled={pending}>Comprar ingresso</Button>
  </Form>;
}

export function TicketsPage() {
  const tickets = useLoaderData<typeof ticketsLoader>();
  const { revalidate, state } = useRevalidator();
  const hasPending = tickets.some(ticket => ticket.status === "pending");
  useEffect(() => {
    if (!hasPending || state !== "idle") return;
    const timer = window.setTimeout(() => { void revalidate(); }, 1000);
    return () => window.clearTimeout(timer);
  }, [hasPending, state, revalidate]);
  return <section>
    <h1 id="page-title" tabIndex={-1} className="text-3xl font-bold">Meus ingressos</h1>
    {tickets.length ? <ul className="mt-5 grid gap-4 md:grid-cols-2">{tickets.map(ticket =>
      <li key={ticket.ticketId}><Panel className="grid gap-2 p-5">
        <h2 className="font-bold">{ticket.eventName}</h2>
        <p>Código <strong>{ticket.code}</strong></p>
        <p>Estado: {states[ticket.status]}</p>
      </Panel></li>)}</ul> : <p className="mt-5">Você ainda não tem ingressos.</p>}
  </section>;
}
