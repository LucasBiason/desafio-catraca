import { PurchaseForm } from "./tickets";
import { ButtonLink } from "../components/button";
import { loadSession } from "./layout";
import { CalendarDays } from "lucide-react";
import { useLoaderData, useRouteLoaderData, type LoaderFunctionArgs } from "react-router";
import { eventRead, type EventOffer } from "./events";
import { Panel } from "../components/panel";
import { TicketArt } from "../components/ticket-art";

export function storefrontLoader({ request }: LoaderFunctionArgs) {
  return eventRead<EventOffer[]>("/events", request.signal);
}

export function Storefront() {
  const events = useLoaderData<typeof storefrontLoader>();
  const session = useRouteLoaderData<typeof loadSession>("0");
  return (
    <>
      <div className="brand-surface storefront-hero">
        <div className="relative z-10 max-w-lg">
          <h1 id="page-title" tabIndex={-1} className="display-title">Vitrine de eventos</h1>
          <p className="mt-4 max-w-sm text-base leading-relaxed text-brand-muted md:text-lg">
            Consulte a programação e encontre eventos para participar.
          </p>
        </div>
        <TicketArt />
      </div>
      <section className="mt-9 md:mt-12" aria-labelledby="eventos">
        <h2 id="eventos" className="text-xl font-bold tracking-tight md:text-2xl">Próximos eventos</h2>
        {events.length ? <ul className="mt-4 grid gap-4 md:grid-cols-2">
          {events.map(event => <li key={event.id}><Panel className="h-full p-5">
            <h3 className="text-lg font-bold">{event.name}</h3>
            <p className="mt-2">{event.location}</p>
            <time dateTime={event.starts_at}>{new Date(event.starts_at).toLocaleString("pt-BR", { timeZone: "UTC" })} UTC</time>
            <p className="mt-3 font-semibold">{(event.price_cents / 100).toLocaleString("pt-BR", { style: "currency", currency: "BRL" })}</p>
          <p>{event.available_seats === 0 ? "Ingressos esgotados" : `Vagas disponíveis: ${event.available_seats}`}</p>
            {event.available_seats > 0 && (session?.user?.role === "participant" ? <PurchaseForm eventId={event.id} /> : !session?.user && <ButtonLink to="/login" className="mt-4">Entrar para comprar</ButtonLink>)}
          </Panel></li>)}
        </ul> : <Panel className="mt-4 flex min-h-36 flex-col items-center justify-center gap-3 px-5 py-7 text-center">
          <span className="rounded-xl bg-muted p-3"><CalendarDays size={22} aria-hidden="true" /></span>
          <p className="text-sm font-medium text-muted-foreground">Nenhum evento disponível.</p>
        </Panel>}
      </section>
    </>
  );
}
