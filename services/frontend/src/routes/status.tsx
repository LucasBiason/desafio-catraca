import { isRouteErrorResponse, useRouteError } from "react-router";
import { ButtonLink } from "../components/button";

function Status({ title, detail, to, action }: {
  title: string;
  detail: string;
  to: string;
  action: string;
}) {
  return (
    <section className="mx-auto max-w-xl rounded-(--radius-card) border border-border bg-card p-6 md:p-9">
      <h1 id="page-title" tabIndex={-1} className="text-2xl font-bold tracking-tight">{title}</h1>
      <p className="mt-2 mb-6 text-muted-foreground">{detail}</p>
      <ButtonLink to={to}>{action}</ButtonLink>
    </section>
  );
}

export function NotFound() {
  return <Status title="Página não encontrada" detail="Confira o endereço ou abra a vitrine." to="/" action="Ir à vitrine" />;
}

export function RouteError() {
  const error = useRouteError();
  if (isRouteErrorResponse(error) && error.status === 404) return <NotFound />;
  if (isRouteErrorResponse(error) && error.status === 403) {
    const detail = typeof error.data === "string" ? error.data : "Esta área exige uma conta de organizador.";
    return <Status title="Acesso restrito" detail={detail} to="/account" action="Ir à minha conta" />;
  }
  return <Status title="Não foi possível carregar a página" detail="Tente novamente em instantes." to="/" action="Ir à vitrine" />;
}
