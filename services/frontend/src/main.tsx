import "@fontsource-variable/inter/wght.css";
import "./styles.css";
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { createBrowserRouter } from "react-router";
import { RouterProvider } from "react-router/dom";
import { AccountPage, accountLoader, logoutAction } from "./routes/account";
import { Auth, authAction } from "./routes/auth";
import { EventDetail, EventsPage, NewEventPage, eventAction, eventsLoader } from "./routes/events";
import { Layout, loadSession } from "./routes/layout";
import { NotFound, RouteError } from "./routes/status";
import { TicketsPage, ticketsLoader, purchaseAction } from "./routes/tickets";
import { PublishedEventPage, publishedEventLoader, Storefront, storefrontLoader } from "./routes/storefront";

const router = createBrowserRouter([
  {
    Component: Layout,
    loader: loadSession,
    HydrateFallback: () => <p role="status" className="page-width py-8">Carregando a Catraca…</p>,
    ErrorBoundary: RouteError,
    children: [
      { index: true, Component: Storefront, loader: storefrontLoader, handle: { title: "Vitrine" } },
      { path: "events/:eventId", Component: PublishedEventPage, loader: publishedEventLoader, action: purchaseAction, ErrorBoundary: RouteError, handle: { title: "Detalhes do evento" } },
      { path: "login", element: <Auth mode="login" />, action: authAction("login"), handle: { title: "Entrar" } },
      { path: "register", element: <Auth mode="register" />, action: authAction("register"), handle: { title: "Criar conta" } },
      { path: "me/tickets", Component: TicketsPage, loader: ticketsLoader, ErrorBoundary: RouteError, handle: { title: "Meus ingressos" } },
      { path: "account", element: <AccountPage />, loader: accountLoader("account"), ErrorBoundary: RouteError, handle: { title: "Minha conta" } },
      { path: "organizer", element: <AccountPage organizer />, loader: accountLoader("organizer"), ErrorBoundary: RouteError, handle: { title: "Gestão" } },
      { path: "organizer/events", Component: EventsPage, loader: eventsLoader, action: eventAction, ErrorBoundary: RouteError, handle: { title: "Meus eventos" } },
      { path: "organizer/events/new", Component: NewEventPage, loader: accountLoader("organizer"), action: eventAction, ErrorBoundary: RouteError, handle: { title: "Novo evento" } },
      { path: "organizer/events/:eventId", Component: EventDetail, loader: eventsLoader, action: eventAction, ErrorBoundary: RouteError, handle: { title: "Evento" } },
      { path: "logout", action: logoutAction, Component: NotFound, handle: { title: "Página não encontrada" } },
      { path: "*", Component: NotFound, handle: { title: "Página não encontrada" } },
    ],
  },
]);

createRoot(document.getElementById("root")!).render(
  <StrictMode><RouterProvider router={router} /></StrictMode>,
);
