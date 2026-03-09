import Link from "next/link";
import { Activity, LayoutDashboard } from "lucide-react";

export default function DashboardPage() {
  return (
    <main className="mx-auto min-h-screen max-w-6xl px-5 py-8">
      <header className="mb-8">
        <div className="mb-2 flex items-center gap-2 text-cyan-300">
          <LayoutDashboard size={16} /> Dashboard
        </div>
        <h1 className="text-3xl font-bold">Control Tower Shell</h1>
        <p className="mt-2 text-sm text-slate-300">Phase 2 foundation with CRM and pipeline modules.</p>
      </header>

      <section className="mb-6 flex gap-3">
        <Link href="/leads" className="rounded-lg bg-cyan-400 px-4 py-2 text-sm font-semibold text-slate-950">
          Open Leads
        </Link>
        <Link href="/pipeline" className="rounded-lg border border-white/20 px-4 py-2 text-sm">
          Open Pipeline
        </Link>
      </section>

      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        {["Leads Today", "Pipeline Movement", "Appointments", "Agent Health"].map((title) => (
          <div key={title} className="rounded-2xl border border-white/10 bg-white/5 p-5">
            <div className="mb-2 flex items-center gap-2 text-cyan-300">
              <Activity size={14} /> {title}
            </div>
            <p className="text-sm text-slate-300">Widget scaffold</p>
          </div>
        ))}
      </section>
    </main>
  );
}
