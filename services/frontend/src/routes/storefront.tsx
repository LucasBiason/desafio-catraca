import { PurchaseForm, type purchaseAction } from "./tickets";
import { ButtonLink } from "../components/button";
import { authPath, eventDestination } from "../event-navigation";
import { identity } from "../identity";
import type { loadSession } from "./layout";
import { CalendarDays } from "lucide-react";
import { Link, redirect, useActionData, useLoaderData, useRouteLoaderData, type LoaderFunctionArgs } from "react-router";
import { eventRead, type EventOffer } from "./events";
import { Notice, Panel } from "../components/panel";
import { TicketArt } from "../components/ticket-art";

export function storefrontLoader({ request }: LoaderFunctionArgs) {
  return eventRead<EventOffer[]>("/events", request.signal);
}

export async function publishedEventLoader(args: LoaderFunctionArgs) {
  const path = eventDestination("/events/" + args.params.eventId);
  if (!path) throw new Response(null, { status: 404 });

  const events = await storefrontLoader(args);
  const event = events.find(offer => path === "/events/" + offer.id);
  if (!event) throw new Response(null, { status: 404 });

  const { user } = await identity.session(args.request.signal);
  if (!user) throw redirect(authPath("/login", path));
  return { event, role: user.role };
}

function OfferDetails({ event }: { event: EventOffer }) {
  return <>
    <p className="mt-2">{event.location}</p>
    <time dateTime={event.starts_at}>{new Date(event.starts_at).toLocaleString("pt-BR", { timeZone: "UTC" })} UTC</time>
    <p className="mt-3 font-semibold">{(event.price_cents / 100).toLocaleString("pt-BR", { style: "currency", currency: "BRL" })}</p>
    <p>{event.available_seats === 0 ? "Ingressos esgotados" : `Vagas disponíveis: ${event.available_seats}`}</p>
  </>;
}

export function PublishedEventPage() {
  const { event, role } = useLoaderData<typeof publishedEventLoader>();
  const result = useActionData<typeof purchaseAction>();
  return <section className="mx-auto max-w-3xl">
    <Link className="text-link" to="/">Vitrine de eventos</Link>
    <h1 id="page-title" tabIndex={-1} className="mt-4 break-words text-3xl font-bold">{event.name}</h1>
    <Panel className="mt-6 p-5 sm:p-7">
      <OfferDetails event={event} />
      {result?.error && <div className="mt-4"><Notice tone="error">{result.error}</Notice></div>}
      {role === "participant" && event.available_seats > 0 && <PurchaseForm key={event.id} />}
    </Panel>
  </section>;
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
          {events.map(event => {
            const path = "/events/" + event.id;
            return <li key={event.id}><Panel className="relative h-full p-5">
              <h3 className="text-lg font-bold">
                <Link className="text-link after:absolute after:inset-0" to={path}>{event.name}</Link>
              </h3>
              <OfferDetails event={event} />
              {event.available_seats > 0 && session?.user?.role !== "organizer" &&
                <ButtonLink to={path} className="relative mt-4">Participar</ButtonLink>}
            </Panel></li>;
          })}
        </ul> : <Panel className="mt-4 flex min-h-36 flex-col items-center justify-center gap-3 px-5 py-7 text-center">
          <span className="rounded-xl bg-muted p-3"><CalendarDays size={22} aria-hidden="true" /></span>
          <p className="text-sm font-medium text-muted-foreground">Nenhum evento disponível.</p>
        </Panel>}
      </section>
    </>
  );
}
