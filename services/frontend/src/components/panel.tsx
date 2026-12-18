import type { ComponentProps, ReactNode } from "react";

export function Panel({ className = "", ...props }: ComponentProps<"div">) {
  return <div className={`rounded-(--radius-card) border border-border bg-card shadow-sm ${className}`} {...props} />;
}

export function Notice({ children, tone }: { children: ReactNode; tone: "error" | "success" }) {
  const style = tone === "error"
    ? "border-destructive/25 bg-destructive/5 text-destructive"
    : "border-success/25 bg-success/5 text-success";

  return (
    <p role={tone === "error" ? "alert" : "status"} className={`rounded-lg border px-3 py-2 text-sm ${style}`}>
      {children}
    </p>
  );
}
