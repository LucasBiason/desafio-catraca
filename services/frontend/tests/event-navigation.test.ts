import assert from "node:assert/strict";
import { test } from "node:test";
import { authPath, eventDestination } from "../src/event-navigation.ts";

const uuid = "41b29e10-b9fe-42ba-934b-a531d328a725";
const event = "/events/" + uuid;

test("login and registration retain the same event, including after a successful signup", () => {
  assert.equal(eventDestination(event), event);
  assert.equal(eventDestination("/events/" + uuid.toUpperCase()), event);
  for (const path of ["/login", "/register"] as const) {
    assert.equal(authPath(path, event), path + "?next=" + encodeURIComponent(event));
  }
  const login = new URL(authPath("/login", event, true), "https://catraca.example");
  assert.equal(login.pathname, "/login");
  assert.equal(login.searchParams.get("cadastro"), "concluido");
  assert.equal(eventDestination(login.searchParams.get("next")), event);
});

test("ordinary authentication and invalid destinations carry no return target", () => {
  for (const input of [
    null, "", "/account", "/events/42", "/Events/" + uuid,
    "https://example.test" + event, "//example.test" + event, "/\\example.test" + event,
    "/events/../" + uuid, "/events/%2e%2e/" + uuid, event + "/..",
    event + "/", event + "?id=2", event + "#compra", event + "\n",
    encodeURIComponent(event),
  ]) {
    assert.equal(eventDestination(input), null, JSON.stringify(input));
    assert.equal(authPath("/login", input), "/login");
    assert.equal(authPath("/register", input), "/register");
    assert.equal(authPath("/login", input, true), "/login?cadastro=concluido");
  }
});
