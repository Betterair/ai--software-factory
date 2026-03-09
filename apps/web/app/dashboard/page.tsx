import { Activity, LayoutDashboard } from "lucide-react";

export default function DashboardPage() {
  return (
    <main className="mx-auto min-h-screen max-w-6xl px-5 py-8">
      <header className="mb-8">
        <div className="mb-2 flex items-center gap-2 text-cyan-300"><LayoutDashboard size={16} /> Dashboard</div>
        <h1 className="text-3xl font-bold">Control Tower Shell</h1>
        <p className="mt-2 text-sm text-slate-300">Phase 1 dashboard placeholder for CRM, pipelines, scheduling, and AI agent ops.</p>
      </header>
      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        {[
          "Leads Today",
          "Pipeline Movement",
          "Appointments",
          "Agent Health",
        ].map((title) => (
          <div key={title} className="rounded-2xl border border-white/10 bg-white/5 p-5">
            <div className="mb-2 flex items-center gap-2 text-cyan-300"><Activity size={14} /> {title}</div>
            <p className="text-sm text-slate-300">Placeholder widget (Phase 1)</p>
          </div>
        ))}
      </section>
    </main>
  );
}
