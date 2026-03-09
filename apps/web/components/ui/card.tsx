import { cn } from "@/lib/utils";

export function Card({ className, children }: React.PropsWithChildren<{ className?: string }>) {
  return (
    <div className={cn("rounded-2xl border border-white/10 bg-white/5 p-5 shadow-lg backdrop-blur", className)}>
      {children}
    </div>
  );
}
