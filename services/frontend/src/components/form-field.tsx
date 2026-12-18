import { Input } from "@base-ui/react/input";
import { useId, type ComponentProps } from "react";

type FormFieldProps = Omit<ComponentProps<"input">, "className" | "id"> & { label: string };

export function FormField({ label, ...props }: FormFieldProps) {
  const id = useId();

  return (
    <div className="grid min-w-0 gap-2">
      <label htmlFor={id} className="text-sm font-semibold">{label}</label>
      <Input
        id={id}
        className="min-h-12 w-full min-w-0 rounded-(--radius-input) border border-input bg-card px-3 text-base text-foreground focus-visible:border-ring focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-ring"
        {...props}
      />
    </div>
  );
}
