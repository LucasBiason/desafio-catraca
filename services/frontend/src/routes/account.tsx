import { CalendarDays, LogOut, UserRound } from "lucide-react";
import { redirect, useFetcher, useLoaderData, type ActionFunctionArgs, type LoaderFunctionArgs } from "react-router";
import { Button, ButtonLink } from "../components/button";
import { Notice, Panel } from "../components/panel";
import { identity, IdentityError, type Account } from "../identity";

export function accountLoader(area: "account" | "organizer") {
  return async ({ request }: LoaderFunctionArgs) => {
    try {
      return await identity.account(area, request.signal);
    } catch (error) {
      if (!(error instanceof IdentityError)) throw error;
      if (error.status === 401) throw redirect("/login");
      throw new Response(error.message, { status: error.status || 503 });
    }
  };
}

export async function logoutAction({ request }: ActionFunctionArgs) {
  try {
    await identity.submit("logout", new FormData(), request.signal);
  } catch (error) {
    if (!(error instanceof IdentityError)) throw error;
    if (error.status === 401) return redirect("/");
    return { error: error.message };
  }
  return redirect("/");
}

export function AccountPage({ organizer = false }: { organizer?: boolean }) {
  const { user } = useLoaderData<Account>();
  const logout = useFetcher<typeof logoutAction>();
  const pending = logout.state !== "idle";

  return (
    <section className="mx-auto max-w-3xl py-2 md:py-6">
      <h1 id="page-title" tabIndex={-1} className="text-3xl font-bold tracking-tight md:text-4xl">
        {organizer ? "Gestão de eventos" : "Minha conta"}
      </h1>
      <Panel className="mt-6 p-5 sm:p-7">
        <div className="flex min-w-0 items-center gap-4">
          <span className="shrink-0 rounded-xl bg-muted p-3"><UserRound size={23} aria-hidden="true" /></span>
          <div className="min-w-0">
            <h2 className="break-words text-lg font-bold">{user.name}</h2>
            <p className="mt-0.5 text-sm text-muted-foreground">
              {user.role === "organizer" ? "Organizador" : "Participante"}
            </p>
          </div>
        </div>
        {organizer && (
          <p className="mt-5 flex items-start gap-2 border-t border-border pt-5 text-sm text-muted-foreground">
            <CalendarDays size={18} className="shrink-0" aria-hidden="true" />
            <ButtonLink to="/organizer/events">Gerenciar eventos</ButtonLink>
          </p>
        )}
        {logout.data?.error && <div className="mt-5"><Notice tone="error">{logout.data.error}</Notice></div>}
        <div className="mt-5 flex flex-wrap justify-end gap-2">
          {!organizer && user.role === "organizer" && <ButtonLink to="/organizer">Abrir gestão</ButtonLink>}
          <logout.Form method="post" action="/logout" aria-busy={pending}>
            <Button type="submit" variant="outline" disabled={pending} focusableWhenDisabled>
              <LogOut size={17} aria-hidden="true" /> {pending ? "Saindo…" : "Sair"}
            </Button>
          </logout.Form>
        </div>
      </Panel>
    </section>
  );
}
