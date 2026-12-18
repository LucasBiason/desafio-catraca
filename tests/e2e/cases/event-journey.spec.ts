import { randomUUID } from "node:crypto";
import { expect, test, type Page } from "@playwright/test";

const demoPassword = process.env.CATRACA_E2E_DEMO_PASSWORD;
const partnerKey = process.env.CATRACA_E2E_PARTNER_KEY;

async function login(page: Page, email: string, password: string) {
  await page.goto("/login");
  await page.getByLabel("E-mail", { exact: true }).fill(email);
  await page.getByLabel("Senha", { exact: true }).fill(password);
  await page.getByRole("button", { name: "Entrar", exact: true }).click();
  await expect(page.getByRole("heading", { name: "Minha conta" })).toBeVisible();
}

async function publishEvent(page: Page, name: string) {
  await page.goto("/organizer/events");
  await page.getByLabel("Nome do evento").fill(name);
  const start = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000);
  await page.getByLabel("Início (UTC)").fill(start.toISOString().slice(0, 16));
  await page.getByLabel("Local", { exact: true }).fill("Ambiente de QA");
  await page.getByLabel("Lotação").fill("2");
  await page.getByLabel("Preço (R$)").fill("25");
  await page.getByRole("button", { name: "Criar rascunho" }).click();
  await expect(page.getByRole("heading", { name })).toBeVisible();
  await page.getByRole("button", { name: "Publicar evento" }).click();
  await expect(page.getByText("Publicado", { exact: true })).toBeVisible();
  return page.url();
}

test("organizador publica, participante compra, agente confirma, gestão registra e estorna", async ({ browser }) => {
  if (!demoPassword) throw new Error("Configure CATRACA_E2E_DEMO_PASSWORD de demonstração.");
  const organizer = await browser.newPage();
  const participant = await browser.newPage();
  try {
    const name = "QA Jornada " + randomUUID();
    await login(organizer, "a@example.org", demoPassword);
    const details = await publishEvent(organizer, name);

    const email = randomUUID() + "@example.org";
    const password = randomUUID();
    await participant.goto("/register");
    await participant.getByLabel("Nome", { exact: true }).fill("Participante QA");
    await participant.getByLabel("E-mail", { exact: true }).fill(email);
    await participant.getByLabel("Senha", { exact: true }).fill(password);
    await participant.getByRole("button", { name: "Criar conta", exact: true }).click();
    await expect(participant.getByText("Conta criada. Entre para continuar.")).toBeVisible();
    await login(participant, email, password);

    await participant.goto("/");
    const offer = participant.getByRole("listitem").filter({
      has: participant.getByRole("heading", { name, exact: true }),
    });
    await expect(offer.getByText("Vagas disponíveis: 2")).toBeVisible();
    await offer.getByLabel("Cartão fictício (16 dígitos)").fill("0000000000000001");
    await offer.getByRole("button", { name: "Comprar ingresso" }).click();
    const ticket = participant.getByRole("listitem").filter({
      has: participant.getByRole("heading", { name, exact: true }),
    });
    await expect(ticket.getByText("Estado: Confirmado")).toBeVisible({ timeout: 15_000 });
    const code = await ticket.locator("strong").innerText();

    await organizer.goto(details);
    await organizer.getByLabel("Código do ingresso").fill(code);
    await organizer.getByRole("button", { name: "Validar entrada" }).click();
    await expect(organizer.getByText("Entrada liberada", { exact: true })).toBeVisible();
    await organizer.getByLabel("Código do ingresso").fill(code);
    await organizer.getByRole("button", { name: "Validar entrada" }).click();
    await expect(organizer.getByText("Ingresso já utilizado", { exact: true })).toBeVisible();

    await organizer.getByRole("button", { name: "Cancelar evento", exact: true }).click();
    await organizer.getByRole("button", { name: "Confirmar cancelamento" }).click();
    await expect(organizer.getByText("Cancelado", { exact: true })).toBeVisible();
    await participant.reload();
    await expect(ticket.getByText("Estado: Estornado")).toBeVisible();
  } finally {
    await organizer.close();
    await participant.close();
  }
});

test("parceiro autenticado compra ingresso e organizador acompanha o resultado", async ({ browser, request }) => {
  if (!demoPassword || !partnerKey) throw new Error("Configure as credenciais públicas de demonstração.");
  const organizer = await browser.newPage();
  try {
    const name = "QA Parceiro " + randomUUID();
    await login(organizer, "b@example.org", demoPassword);
    const details = await publishEvent(organizer, name);
    const unauthorized = await request.get("/api/partner/events");
    expect(unauthorized.status()).toBe(401);
    const headers = { "X-Api-Key": partnerKey };
    const catalog = await request.get("/api/partner/events", { headers });
    expect(catalog.ok()).toBe(true);
    const events = await catalog.json();
    const event = events.find((entry: { name: string }) => entry.name === name);
    expect(event).toBeTruthy();
    const purchase = await request.post("/api/partner/events/" + event.id + "/purchases", {
      headers,
      data: { buyerEmail: randomUUID() + "@example.org", cardNumber: "0000000000000001" },
    });
    expect(purchase.status()).toBe(202);
    const created = await purchase.json();
    expect(created.status).toBe("pending");
    await expect.poll(async () => {
      const response = await request.get("/api/partner/tickets/" + created.ticketId, { headers });
      expect(response.ok()).toBe(true);
      return (await response.json()).status;
    }, { timeout: 15_000 }).toBe("confirmed");
    await organizer.goto(details);
    const confirmed = organizer.getByText("Confirmados", { exact: true }).locator("..").locator("dd");
    await expect(confirmed).toHaveText("1");
    await expect((await request.get("/internal/payments/jobs")).status()).toBe(404);
  } finally {
    await organizer.close();
  }
});
