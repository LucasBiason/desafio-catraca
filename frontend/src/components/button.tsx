import { Button as ButtonPrimitive } from "@base-ui/react/button";
import { cva, type VariantProps } from "class-variance-authority";
import { Link, type LinkProps } from "react-router";

const buttonVariants = cva(
  "inline-flex min-h-11 shrink-0 items-center justify-center gap-2 rounded-(--radius-button) border px-4 text-sm font-semibold transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring disabled:cursor-not-allowed disabled:opacity-60 data-disabled:opacity-60",
  {
    variants: {
      variant: {
        primary: "border-transparent bg-primary text-primary-foreground hover:bg-primary-hover",
        outline: "border-input bg-card text-foreground hover:bg-muted",
        ghost: "border-transparent text-foreground hover:bg-muted",
        destructive: "border-transparent bg-destructive text-card hover:bg-destructive/90",
      },
    },
    defaultVariants: { variant: "primary" },
  },
);

type ButtonVariant = VariantProps<typeof buttonVariants>;

export function Button({
  variant,
  className,
  ...props
}: Omit<ButtonPrimitive.Props, "className"> & { className?: string } & ButtonVariant) {
  return <ButtonPrimitive className={buttonVariants({ variant, className })} {...props} />;
}

export function ButtonLink({ variant, className, ...props }: LinkProps & ButtonVariant) {
  return <Link className={buttonVariants({ variant, className })} {...props} />;
}
