export type User = {
  name: string;
  role: "participant" | "organizer";
};

export type Session = { user: User | null };
export type Account = { user: User; csrf: string };
type Mutation = "register" | "login" | "logout";
type ReadEndpoint = "account" | "organizer" | "session" | "csrf";

const genericError = "O serviço está indisponível. Tente novamente.";
const validationError = "Verifique os dados do formulário e tente novamente.";

export class IdentityError extends Error {
  readonly status: number;

  constructor(status: number, message: string) {
    super(message);
    this.status = status;
  }
}

async function request(endpoint: ReadEndpoint | Mutation, options: RequestInit) {
  let response: Response;
  try {
    response = await fetch(`/api/identity/${endpoint}`, {
      ...options,
      credentials: "same-origin",
      cache: "no-store",
      headers: { Accept: "application/json" },
    });
  } catch (error) {
    if (options.signal?.aborted) throw error;
    throw new IdentityError(0, genericError);
  }

  if (!response.ok) {
    const body = await response.json().catch(() => null);
    const fallback = response.status === 422 ? validationError : genericError;
    // Validation error objects can include submitted fields. Only display public messages.
    const message = typeof body?.detail === "string" ? body.detail : fallback;
    throw new IdentityError(response.status, message);
  }

  return response;
}

async function read<T>(endpoint: ReadEndpoint, signal: AbortSignal): Promise<T> {
  const response = await request(endpoint, { signal });
  return response.json();
}

export const identity = {
  session: (signal: AbortSignal) => read<Session>("session", signal),
  account: (endpoint: "account" | "organizer", signal: AbortSignal) => read<Account>(endpoint, signal),

  async submit(endpoint: Mutation, form: FormData, signal: AbortSignal) {
    const { csrf } = await read<{ csrf: string }>("csrf", signal);
    const fields = new URLSearchParams({ csrf });
    if (endpoint !== "logout") {
      fields.set("email", String(form.get("email") ?? ""));
      fields.set("password", String(form.get("password") ?? ""));
    }
    if (endpoint === "register") fields.set("name", String(form.get("name") ?? ""));

    await request(endpoint, { method: "POST", body: fields, signal });
  },
};
