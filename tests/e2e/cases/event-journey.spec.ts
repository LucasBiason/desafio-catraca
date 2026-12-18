import { randomUUID } from "node:crypto";
import { expect, test, type Page } from "@playwright/test";

const demoPassword = process.env.CATRACA_E2E_DEMO_PASSWORD;
const partnerKey = process.env.CATRACA_E2E_PARTNER_KEY;

async function submitLogin(page: Page, email: string, password: string) {
  await page.getByLabel("E-mail", { exact: true }).fill(email);
  await page.getByLabel("Senha", { exact: true }).fill(password);
  await page.getByRole("button", { name: "Entrar", exact: true }).click();
}

async function login(page: Page, email: string, password: string) {
  await page.goto("/login");
  await submitLogin(page, email, password);
  await expect(page.getByRole("heading", { name: "Minha conta" })).toBeVisible();
}

function buyerPath(managementURL: string) {
  return new URL(managementURL).pathname.replace("/organizer", "");
}

async function selectEvent(page: Page, name: string, eventPath: string, seats: number) {
  await page.goto("/");
  const offer = page.getByRole("listitem").filter({
    has: page.getByRole("heading", { name, exact: true }),
  });
  await expect(offer.getByText(`Vagas disponíveis: ${seats}`)).toBeVisible();
  await offer.getByRole("link", { name: "Participar", exact: true }).click();
  await expect(page).toHaveURL(url =>
    url.pathname === "/login" && url.searchParams.get("next") === eventPath
  );
}

async function createDraft(page: Page, name: string, seats = 2) {
  await page.goto("/organizer/events");
  await page.getByRole("link", { name: "Novo evento", exact: true }).click();
  await expect(page).toHaveURL(url => url.pathname === "/organizer/events/new");
  await page.getByLabel("Nome do evento").fill(name);
  const start = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000);
  await page.getByLabel("Início (UTC)").fill(start.toISOString().slice(0, 16));
  await page.getByLabel("Local", { exact: true }).fill("Ambiente de QA");
  await page.getByLabel("Lotação").fill(String(seats));
  await page.getByLabel("Preço (R$)").fill("25");
  await page.getByRole("button", { name: "Criar rascunho" }).click();
  await expect(page.getByRole("heading", { name })).toBeVisible();
  return page.url();
}

async function publishEvent(page: Page, name: string, seats = 2) {
  await createDraft(page, name, seats);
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

    const eventPath = buyerPath(details);
    const email = randomUUID() + "@example.org";
    const password = randomUUID();
    await selectEvent(participant, name, eventPath, 2);
    await participant.getByRole("main").getByRole("link", { name: "Criar conta", exact: true }).click();
    await expect(participant).toHaveURL(url =>
      url.pathname === "/register" && url.searchParams.get("next") === eventPath
    );
    await participant.getByLabel("Nome", { exact: true }).fill("Participante QA");
    await participant.getByLabel("E-mail", { exact: true }).fill(email);
    await participant.getByLabel("Senha", { exact: true }).fill(password);
    await participant.getByRole("button", { name: "Criar conta", exact: true }).click();
    await expect(participant.getByText("Conta criada. Entre para continuar.")).toBeVisible();
    const registeredSession = await participant.request.get("/api/identity/session");
    expect((await registeredSession.json()).user).toBeNull();
    await expect(participant).toHaveURL(url =>
      url.pathname === "/login" && url.searchParams.get("next") === eventPath
    );
    await submitLogin(participant, email, password);
    await expect(participant).toHaveURL(url => url.pathname === eventPath);
    await expect(participant.getByRole("heading", { name, exact: true })).toBeVisible();
    await expect(participant.getByText("Vagas disponíveis: 2")).toBeVisible();
    await participant.getByLabel("Cartão fictício (16 dígitos)").fill("0000000000000001");
    await participant.getByRole("button", { name: "Comprar ingresso" }).click();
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
    await organizer.goto("/organizer/events");
    const cancelledRow = organizer.getByRole("row").filter({ hasText: name });
    await expect(cancelledRow.getByText("Cancelado", { exact: true })).toBeVisible();
    await expect(cancelledRow.getByRole("link", { name: /Ver detalhes/i })).toBeVisible();
    await expect(cancelledRow.getByRole("link", { name: /Editar/i })).toHaveCount(0);
    await participant.reload();
    await expect(ticket.getByText("Estado: Estornado")).toBeVisible();
    await participant.goto(eventPath);
    await expect(participant.getByRole("heading", { name: "Página não encontrada" })).toBeVisible();
    await expect(participant.getByRole("button", { name: "Comprar ingresso" })).toHaveCount(0);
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


test("participante existente retorna ao evento após login e compra a última vaga", async ({ browser }) => {
  if (!demoPassword) throw new Error("Configure CATRACA_E2E_DEMO_PASSWORD de demonstração.");
  const organizer = await browser.newPage();
  const participant = await browser.newPage();
  const staleBuyer = await browser.newPage();
  try {
    const name = "QA Retorno " + randomUUID();
    await login(organizer, "a@example.org", demoPassword);
    const details = await publishEvent(organizer, name, 1);
    const eventPath = buyerPath(details);
    const alternateName = "QA Outra oferta " + randomUUID();
    const alternatePath = buyerPath(await publishEvent(organizer, alternateName));
    const draft = buyerPath(await createDraft(organizer, "QA Rascunho " + randomUUID()));
    const attempt = { form: { cardNumber: "0000000000000001", csrf: "" } };
    expect((await participant.request.post("/api" + eventPath + "/purchases", attempt)).status()).toBe(401);
    expect((await organizer.request.post("/api" + eventPath + "/purchases", attempt)).status()).toBe(403);
    await organizer.goto(details);
    for (const label of ["Confirmados", "Pendentes"]) {
      await expect(organizer.getByText(label, { exact: true }).locator("..").locator("dd")).toHaveText("0");
    }
    await expect(organizer.getByText("Vagas", { exact: true }).locator("..").locator("dd")).toHaveText("1");

    await organizer.goto(eventPath);
    await expect(organizer.getByRole("heading", { name, exact: true })).toBeVisible();
    await expect(organizer.getByRole("button", { name: "Comprar ingresso" })).toHaveCount(0);
    const otherGuest = await browser.newPage();
    try {
      await selectEvent(otherGuest, alternateName, alternatePath, 2);
    } finally {
      await otherGuest.close();
    }

    await selectEvent(participant, name, eventPath, 1);
    await submitLogin(participant, "p@example.org", randomUUID());
    await expect(participant.getByRole("alert")).toBeVisible();
    expect((await (await participant.request.get("/api/identity/session")).json()).user).toBeNull();
    await expect(participant).toHaveURL(url =>
      url.pathname === "/login" && url.searchParams.get("next") === eventPath
    );
    await submitLogin(participant, "p@example.org", demoPassword);
    await expect(participant).toHaveURL(url => url.pathname === eventPath);
    await expect(participant.getByRole("heading", { name, exact: true })).toBeVisible();
    await participant.reload();
    await expect(participant.getByRole("heading", { name, exact: true })).toBeVisible();
    await login(staleBuyer, "p@example.org", demoPassword);
    await staleBuyer.goto(eventPath);
    await staleBuyer.getByLabel("Cartão fictício (16 dígitos)").fill("0000000000000001");

    await participant.context().clearCookies();
    await participant.getByLabel("Cartão fictício (16 dígitos)").fill("0000000000000001");
    await participant.getByRole("button", { name: "Comprar ingresso" }).click();
    await expect(participant).toHaveURL(url =>
      url.pathname === "/login" && url.searchParams.get("next") === eventPath
    );
    await submitLogin(participant, "p@example.org", demoPassword);
    await expect(participant).toHaveURL(url => url.pathname === eventPath);
    await expect(participant.getByLabel("Cartão fictício (16 dígitos)")).toHaveValue("");
    await participant.getByLabel("Cartão fictício (16 dígitos)").fill("0000000000000001");
    await participant.getByRole("button", { name: "Comprar ingresso" }).click();
    const ticket = participant.getByRole("listitem").filter({
      has: participant.getByRole("heading", { name, exact: true }),
    });
    await expect(ticket.getByText("Estado: Confirmado")).toBeVisible({ timeout: 15_000 });
    await staleBuyer.getByRole("button", { name: "Comprar ingresso" }).click();
    await expect(staleBuyer.getByRole("alert")).toHaveText("Ingressos esgotados");
    await expect(staleBuyer.getByRole("button", { name: "Comprar ingresso" })).toHaveCount(0);
    await participant.goto(eventPath);
    await expect(participant.getByText("Ingressos esgotados", { exact: true })).toBeVisible();
    await expect(participant.getByRole("button", { name: "Comprar ingresso" })).toHaveCount(0);
    const csrfResponse = await participant.request.get("/api/identity/csrf");
    const { csrf } = await csrfResponse.json();
    const soldOut = await participant.request.post("/api" + eventPath + "/purchases", {
      form: { cardNumber: "0000000000000001", csrf },
    });
    expect(soldOut.status()).toBe(409);
    await participant.goto("/");
    const alternateOffer = participant.getByRole("listitem").filter({
      has: participant.getByRole("heading", { name: alternateName, exact: true }),
    });
    await alternateOffer.getByRole("link", { name: "Participar", exact: true }).click();
    await expect(participant).toHaveURL(url => url.pathname === alternatePath);
    await expect(participant.getByRole("heading", { name: alternateName, exact: true })).toBeVisible();
    for (const unavailable of [draft, "/events/" + randomUUID(), "/events/invalid"]) {
      await participant.goto(unavailable);
      await expect(participant.getByRole("heading", { name: "Página não encontrada" })).toBeVisible();
      await expect(participant.getByRole("button", { name: "Comprar ingresso" })).toHaveCount(0);
    }
  } finally {
    await organizer.close();
    await participant.close();
    await staleBuyer.close();
  }
});

test("autenticação rejeita destinos externos ou malformados e conserva acesso comum à conta", async ({ browser, baseURL }) => {
  if (!demoPassword || !baseURL) throw new Error("Configure CATRACA_E2E_DEMO_PASSWORD de demonstração.");
  const origin = new URL(baseURL).origin;
  const path = "/events/" + randomUUID();
  const destinations = [
    null, "https://example.org" + path, "//example.org" + path, "/\\example.org" + path,
    "/events/../account", "/events/%2e%2e/account", path + "?other=1", path + "#bad", "/events/no-uuid",
    encodeURIComponent(path),
  ];
  for (const next of destinations) {
    const page = await browser.newPage();
    try {
      const suffix = next === null ? "" : "?next=" + encodeURIComponent(next);
      await page.goto("/login" + suffix);
      await expect(page.getByRole("main").getByRole("link", { name: "Criar conta", exact: true })).toHaveAttribute("href", "/register");
      await submitLogin(page, "p@example.org", demoPassword);
      await expect(page).toHaveURL(url => url.pathname === "/account" && url.origin === origin);
      await expect(page.getByRole("heading", { name: "Minha conta" })).toBeVisible();
    } finally {
      await page.close();
    }
  }

  const signup = await browser.newPage();
  try {
    const email = randomUUID() + "@example.org";
    const password = randomUUID();
    await signup.goto("/register?next=" + encodeURIComponent("https://example.org" + path));
    await signup.getByLabel("Nome", { exact: true }).fill("Participante Navegação QA");
    await signup.getByLabel("E-mail", { exact: true }).fill(email);
    await signup.getByLabel("Senha", { exact: true }).fill(password);
    await signup.getByRole("button", { name: "Criar conta", exact: true }).click();
    await expect(signup).toHaveURL(url => url.pathname === "/login" && !url.searchParams.has("next") && url.origin === origin);
    expect((await (await signup.request.get("/api/identity/session")).json()).user).toBeNull();
    await submitLogin(signup, email, password);
    await expect(signup).toHaveURL(url => url.pathname === "/account" && url.origin === origin);
  } finally {
    await signup.close();
  }
});

test("gestão lista eventos com status e ações e separa o cadastro em uma página protegida", async ({ browser }) => {
  if (!demoPassword) throw new Error("Configure CATRACA_E2E_DEMO_PASSWORD de demonstração.");
  const organizer = await browser.newPage();
  const otherOrganizer = await browser.newPage();
  const visitor = await browser.newPage();
  try {
    const name = "QA Gestão " + randomUUID();
    await login(organizer, "a@example.org", demoPassword);
    const details = await createDraft(organizer, name, 2);
    await organizer.goto("/organizer/events");
    await expect(organizer.getByRole("heading", { name: "Meus eventos" })).toBeVisible();
    await expect(organizer.getByRole("table")).toBeVisible();
    for (const column of ["Evento", "Status", "Início (UTC)", "Local", "Lotação", "Preço", "Ações"]) {
      await expect(organizer.getByRole("columnheader", { name: column, exact: true })).toBeVisible();
    }
    await expect(organizer.getByLabel("Nome do evento")).toHaveCount(0);
    const row = organizer.getByRole("row").filter({ hasText: name });
    await expect(row.getByText("Rascunho", { exact: true })).toBeVisible();
    await expect(row.getByText("Ambiente de QA")).toBeVisible();
    await expect(row.getByRole("cell", { name: "2", exact: true })).toBeVisible();
    await expect(row.getByRole("cell", { name: /R\$\s*25,00/ })).toBeVisible();
    await expect(row.locator("time")).toHaveAttribute("datetime", /T/);
    await row.getByRole("link", { name: /Editar/i }).click();
    await expect(organizer).toHaveURL(details + "#editar");
    await expect(organizer.getByRole("heading", { name: "Editar evento" })).toBeFocused();
    const startField = organizer.getByLabel("Início (UTC)");
    const savedStart = await startField.inputValue();
    const yesterday = new Date(Date.now() - 24 * 60 * 60 * 1000);
    await startField.fill(yesterday.toISOString().slice(0, 16));
    await organizer.getByRole("button", { name: "Salvar alterações" }).click();
    await expect(organizer.getByText("Escolha um início no futuro.", { exact: true })).toBeVisible();
    await expect(organizer).toHaveURL(url => url.pathname === new URL(details).pathname);
    await startField.fill(savedStart);
    await organizer.getByLabel("Local", { exact: true }).fill("Auditório Principal");
    await organizer.getByLabel("Lotação").fill("3");
    await organizer.getByLabel("Preço (R$)").fill("30");
    const saveResponse = organizer.waitForResponse(response =>
      new URL(response.url()).pathname === "/api" + new URL(details).pathname + "/edit" &&
      response.request().method() === "POST"
    );
    await organizer.getByRole("button", { name: "Salvar alterações" }).click();
    expect((await saveResponse).ok()).toBe(true);
    await expect(organizer).toHaveURL(url => url.pathname === "/organizer/events");
    await expect(row.getByText("Rascunho", { exact: true })).toBeVisible();
    await expect(row.getByText("Auditório Principal")).toBeVisible();
    await expect(row.getByRole("cell", { name: "3", exact: true })).toBeVisible();
    await expect(row.getByRole("cell", { name: /R\$\s*30,00/ })).toBeVisible();
    await organizer.reload();
    await expect(row.getByText("Auditório Principal")).toBeVisible();
    await row.getByRole("link", { name: /Editar/i }).click();
    await expect(organizer.getByLabel("Local", { exact: true })).toHaveValue("Auditório Principal");
    await expect(organizer.getByLabel("Lotação")).toHaveValue("3");
    await organizer.getByRole("button", { name: "Publicar evento" }).click();
    await expect(organizer.getByText("Publicado", { exact: true })).toBeVisible();
    await organizer.goto("/organizer/events");
    await expect(row.getByText("Publicado", { exact: true })).toBeVisible();
    await expect(row.getByText("Auditório Principal")).toBeVisible();
    await expect(row.getByRole("link", { name: /Editar/i })).toBeVisible();

    const otherName = "QA Gestão B " + randomUUID();
    await login(otherOrganizer, "b@example.org", demoPassword);
    await createDraft(otherOrganizer, otherName);
    await otherOrganizer.goto("/organizer/events");
    await expect(otherOrganizer.getByRole("row").filter({ hasText: otherName })).toBeVisible();
    await expect(otherOrganizer.getByRole("row").filter({ hasText: name })).toHaveCount(0);

    await organizer.reload();
    await expect(row).toBeVisible();
    await expect(organizer.getByRole("row").filter({ hasText: otherName })).toHaveCount(0);

    for (const path of ["/organizer/events", "/organizer/events/new"]) {
      await visitor.goto(path);
      await expect(visitor).toHaveURL(url => url.pathname === "/login");
      await expect(visitor.getByRole("table")).toHaveCount(0);
    }
    await login(visitor, "p@example.org", demoPassword);
    for (const path of ["/organizer/events", "/organizer/events/new"]) {
      await visitor.goto(path);
      await expect(visitor.getByRole("heading", { name: "Acesso restrito" })).toBeVisible();
      await expect(visitor.getByLabel("Nome do evento")).toHaveCount(0);
      await expect(visitor.getByRole("table")).toHaveCount(0);
    }
  } finally {
    await organizer.close();
    await otherOrganizer.close();
    await visitor.close();
  }
});
