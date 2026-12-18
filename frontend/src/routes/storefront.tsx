import { CalendarDays } from "lucide-react";
import { Panel } from "../components/panel";
import { TicketArt } from "../components/ticket-art";

export function Storefront() {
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
        <Panel className="mt-4 flex min-h-36 flex-col items-center justify-center gap-3 px-5 py-7 text-center">
          <span className="rounded-xl bg-muted p-3"><CalendarDays size={22} aria-hidden="true" /></span>
          <p className="text-sm font-medium text-muted-foreground">Nenhum evento disponível.</p>
        </Panel>
      </section>
    </>
  );
}
