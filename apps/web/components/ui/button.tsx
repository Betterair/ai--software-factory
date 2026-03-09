import { cn } from "@/lib/utils";

export function Button({ className, children }: React.PropsWithChildren<{ className?: string }>) {
  return (
    <button
      className={cn(
        "rounded-xl bg-cyan-400 px-4 py-2 text-sm font-semibold text-slate-950 transition hover:bg-cyan-300",
        className,
      )}
    >
      {children}
    </button>
  );
}
