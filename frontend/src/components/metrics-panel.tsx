import { Panel } from "./panel";

export type EventMetrics = {
  confirmed: number;
  pending: number;
  checkins: number;
  available_seats: number;
  revenue_cents: number;
  refunded: number;
};

const money = new Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL" });

export function MetricsPanel({ metrics }: { metrics: EventMetrics }) {
  const indicators = [
    ["Confirmados", metrics.confirmed],
    ["Pendentes", metrics.pending],
    ["Check-ins", metrics.checkins],
    ["Vagas", metrics.available_seats],
    ["Receita", money.format(metrics.revenue_cents / 100)],
    ["Estornados", metrics.refunded],
  ] as const;

  return (
    <section aria-labelledby="indicators-title" className="mt-6">
      <h2 id="indicators-title" className="mb-3 text-xl font-bold tracking-tight">Indicadores do evento</h2>
      <dl className="grid grid-cols-2 gap-3 sm:grid-cols-3">
        {indicators.map(([label, value]) => (
          <Panel key={label} className="min-w-0 p-4">
            <dt className="text-sm text-muted-foreground">{label}</dt>
            <dd className="mt-1 break-words text-xl font-bold tracking-tight tabular-nums sm:text-2xl">{value}</dd>
          </Panel>
        ))}
      </dl>
    </section>
  );
}
