import assert from "node:assert/strict";
import { test } from "node:test";
import { identity, IdentityError } from "../src/identity.ts";

const signal = new AbortController().signal;

test("requests a same-origin CSRF token and submits only allowed registration fields", async ({ mock }) => {
  const responses = [
    Response.json({ csrf: "csrf-sintetico" }),
    Response.json({ detail: "Conta criada." }, { status: 201 }),
  ];
  const fetch = mock.method(globalThis, "fetch", async () => responses.shift()!);
  const form = new FormData();
  form.set("name", "Pessoa de teste");
  form.set("email", "pessoa@example.test");
  form.set("password", "senha-sintetica");
  form.set("role", "organizer");

  await identity.submit("register", form, signal);

  const [csrf, register] = fetch.mock.calls;
  assert.equal(csrf.arguments[0], "/api/identity/csrf");
  assert.equal(csrf.arguments[1]?.credentials, "same-origin");
  assert.equal(csrf.arguments[1]?.cache, "no-store");
  assert.equal(csrf.arguments[1]?.signal, signal);
  assert.equal(register.arguments[0], "/api/identity/register");
  assert.equal(register.arguments[1]?.method, "POST");
  assert.equal(register.arguments[1]?.credentials, "same-origin");
  const body = register.arguments[1]?.body;
  assert.ok(body instanceof URLSearchParams);
  assert.deepEqual(Object.fromEntries(body), {
    csrf: "csrf-sintetico",
    email: "pessoa@example.test",
    password: "senha-sintetica",
    name: "Pessoa de teste",
  });
});

test("preserves the status and public message for restricted routes", async ({ mock }) => {
  mock.method(globalThis, "fetch", async () =>
    Response.json({ detail: "Acesso restrito à organização." }, { status: 403 }),
  );

  await assert.rejects(identity.account("organizer", signal), {
    status: 403,
    message: "Acesso restrito à organização.",
  });
});

test("does not expose submitted data from validation details", async ({ mock }) => {
  const responses = [
    Response.json({ csrf: "csrf-sintetico" }),
    Response.json({ detail: [{ input: "senha-sintetica" }] }, { status: 422 }),
  ];
  mock.method(globalThis, "fetch", async () => responses.shift()!);

  await assert.rejects(identity.submit("login", new FormData(), signal), {
    status: 422,
    message: "Verifique os dados do formulário e tente novamente.",
  });
});

test("treats network failure as unavailable", async ({ mock }) => {
  mock.method(globalThis, "fetch", async () => {
    throw new TypeError("Network request failed");
  });

  await assert.rejects(identity.session(signal), IdentityError);
});

test("accepts an empty logout response and sends only CSRF", async ({ mock }) => {
  const responses = [
    Response.json({ csrf: "csrf-sintetico" }),
    new Response(null, { status: 204 }),
  ];
  const fetch = mock.method(globalThis, "fetch", async () => responses.shift()!);

  await identity.submit("logout", new FormData(), signal);
  const logout = fetch.mock.calls[1].arguments;
  assert.equal(logout[0], "/api/identity/logout");
  assert.equal(logout[1]?.method, "POST");
  assert.equal(logout[1]?.body?.toString(), "csrf=csrf-sintetico");
});
