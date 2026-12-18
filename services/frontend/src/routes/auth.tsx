import { Form, Link, redirect, useActionData, useNavigation, useSearchParams, type ActionFunctionArgs } from "react-router";
import { Button } from "../components/button";
import { FormField } from "../components/form-field";
import { Notice } from "../components/panel";
import { TicketArt } from "../components/ticket-art";
import { authPath, eventDestination } from "../event-navigation";
import { identity, IdentityError } from "../identity";

type AuthMode = "register" | "login";

export function authAction(mode: AuthMode) {
  return async ({ request }: ActionFunctionArgs) => {
    try {
      await identity.submit(mode, await request.formData(), request.signal);
    } catch (error) {
      if (!(error instanceof IdentityError)) throw error;
      return { error: error.message };
    }
    const next = eventDestination(new URL(request.url).searchParams.get("next"));
    return redirect(mode === "register" ? authPath("/login", next, true) : next ?? "/account");
  };
}

export function Auth({ mode }: { mode: AuthMode }) {
  const registering = mode === "register";
  const action = useActionData<{ error: string }>();
  const [searchParams] = useSearchParams();
  const next = searchParams.get("next");
  const pending = useNavigation().formMethod === "POST";

  return (
    <div className="auth-layout overflow-hidden rounded-(--radius-card) border border-border bg-card shadow-sm">
      <div className="brand-surface auth-art" aria-hidden="true"><TicketArt /></div>
      <section className="auth-content">
        <h1 id="page-title" tabIndex={-1} className="text-3xl font-bold tracking-tight md:text-4xl">
          {registering ? "Criar conta" : "Entrar"}
        </h1>
        <p className="mt-2 text-sm leading-relaxed text-muted-foreground">
          {registering ? "Cadastre-se como participante." : "Acesse sua conta Catraca."}
        </p>
        <Form method="post" action={authPath(registering ? "/register" : "/login", next)} aria-busy={pending} className="mt-6 grid gap-4" key={mode}>
          {action?.error && <Notice tone="error">{action.error}</Notice>}
          {!registering && !action?.error && searchParams.get("cadastro") === "concluido" && (
            <Notice tone="success">Conta criada. Entre para continuar.</Notice>
          )}
          {registering && <FormField label="Nome" name="name" autoComplete="name" required />}
          <FormField label="E-mail" name="email" type="email" autoComplete="email" required />
          <FormField
            label="Senha"
            name="password"
            type="password"
            autoComplete={registering ? "new-password" : "current-password"}
            maxLength={1024}
            required
          />
          <Button type="submit" className="mt-1 w-full" focusableWhenDisabled disabled={pending}>
            {pending ? "Aguarde…" : registering ? "Criar conta" : "Entrar"}
          </Button>
        </Form>
        <p className="mt-6 text-sm leading-relaxed text-muted-foreground">
          {registering ? "Já tem uma conta? " : "Ainda não tem uma conta? "}
          <Link className="text-link" to={authPath(registering ? "/login" : "/register", next)}>
            {registering ? "Entrar" : "Criar conta"}
          </Link>
        </p>
      </section>
    </div>
  );
}
