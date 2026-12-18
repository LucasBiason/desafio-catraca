const eventPath = /^\/events\/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$/;

export function eventDestination(value: string | null) {
  return value && eventPath.test(value) ? value.toLowerCase() : null;
}

export function authPath(path: "/login" | "/register", next: string | null, registered = false) {
  const query = new URLSearchParams();
  if (registered) query.set("cadastro", "concluido");
  const destination = eventDestination(next);
  if (destination) query.set("next", destination);
  return query.size > 0 ? path + "?" + query.toString() : path;
}
