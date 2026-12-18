import { useEffect } from "react";
import { Link, NavLink, Outlet, useLoaderData, useLocation, useMatches, type LoaderFunctionArgs } from "react-router";
import { ButtonLink } from "../components/button";
import { Notice } from "../components/panel";
import { authPath } from "../event-navigation";
import { identity, IdentityError } from "../identity";

export async function loadSession({ request }: LoaderFunctionArgs) {
  try {
    const { user } = await identity.session(request.signal);
    return { user, unavailable: false };
  } catch (error) {
    if (!(error instanceof IdentityError)) throw error;
    return { user: null, unavailable: true };
  }
}

const navLink = "nav-link inline-flex min-h-11 items-center rounded-md px-2.5 text-sm font-semibold focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring";

export function Layout() {
  const { user, unavailable } = useLoaderData<typeof loadSession>();
  const { pathname, search, hash } = useLocation();
  const next = pathname === "/login" || pathname === "/register" ? new URLSearchParams(search).get("next") : null;
  const route = useMatches().at(-1);
  const title = (route?.handle as { title?: string } | undefined)?.title;

  useEffect(() => {
    document.title = title ? `${title} · Catraca` : "Catraca";
  }, [title]);

  useEffect(() => {
    const heading = (hash === "#editar" && document.getElementById("editar")) || document.getElementById("page-title");
    if (heading) heading.focus();
  }, [pathname, hash]);

  return (
    <>
      <a className="skip-link" href="#conteudo">Ir para o conteúdo</a>
      <header className="border-b border-border bg-card">
        <div className="page-width site-header">
          <Link to="/" className="site-brand inline-flex items-center gap-2.5 rounded-md font-bold tracking-tight focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring">
            <img src="/logo.svg" alt="" width={38} height={38} />
            Catraca
          </Link>
          <nav aria-label="Navegação principal" className="site-nav flex flex-wrap items-center gap-1 md:gap-3">
            <NavLink className={navLink} to="/" end>Vitrine</NavLink>
            {user && <NavLink className={navLink} to="/account">Minha conta</NavLink>}
            {user?.role === "participant" && <NavLink className={navLink} to="/me/tickets">Meus ingressos</NavLink>}
            {user?.role === "organizer" && <NavLink className={navLink} to="/organizer">Gestão</NavLink>}
          </nav>
          {!user && (
            <div className="site-actions flex items-center gap-1.5 md:gap-2">
              <ButtonLink to={authPath("/login", next)} variant="ghost" className="max-sm:px-2.5">Entrar</ButtonLink>
              <ButtonLink to={authPath("/register", next)} className="max-sm:px-2.5">Criar conta</ButtonLink>
            </div>
          )}
        </div>
      </header>
      <main id="conteudo" className="page-width py-6 md:py-10" tabIndex={-1}>
        {unavailable && <div className="mb-5"><Notice tone="error">A sessão está indisponível. Tente novamente.</Notice></div>}
        <Outlet />
      </main>
    </>
  );
}
