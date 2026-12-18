import { AlertDialog } from "@base-ui/react/alert-dialog";
import { Form } from "react-router";
import { Button } from "./button";
import { Notice, Panel } from "./panel";

export function CancelEventPanel({ busy, error }: { busy: boolean; error?: string }) {
  return (
    <Panel className="mt-6 flex flex-wrap items-center justify-between gap-4 p-5">
      <div>
        <h2 className="text-xl font-bold tracking-tight">Cancelamento</h2>
        <p className="mt-1 text-sm text-muted-foreground">Encerramento definitivo do evento e das vendas.</p>
      </div>
      <AlertDialog.Root>
        <AlertDialog.Trigger render={<Button variant="outline" disabled={busy} />}>
          Cancelar evento
        </AlertDialog.Trigger>
        <AlertDialog.Portal>
          <AlertDialog.Backdrop className="fixed inset-0 z-40 bg-foreground/50" />
          <AlertDialog.Popup className="fixed top-1/2 left-1/2 z-50 max-h-[90vh] w-[calc(100%-2rem)] max-w-md -translate-x-1/2 -translate-y-1/2 overflow-auto rounded-(--radius-card) border border-border bg-card p-6 shadow-xl">
            <AlertDialog.Title className="text-xl font-bold">Cancelar evento?</AlertDialog.Title>
            <AlertDialog.Description className="mt-3 text-sm leading-relaxed text-muted-foreground">
              As vendas serão encerradas, as compras pendentes canceladas e os ingressos confirmados estornados. Esta ação é definitiva.
            </AlertDialog.Description>
            {error && <div className="mt-4"><Notice tone="error">{error}</Notice></div>}
            <Form method="post" className="mt-6 flex flex-wrap justify-end gap-2" aria-busy={busy}>
              <input type="hidden" name="intent" value="cancel" />
              <AlertDialog.Close render={<Button variant="outline" disabled={busy} />}>Voltar</AlertDialog.Close>
              <Button type="submit" variant="destructive" disabled={busy}>Confirmar cancelamento</Button>
            </Form>
          </AlertDialog.Popup>
        </AlertDialog.Portal>
      </AlertDialog.Root>
    </Panel>
  );
}
