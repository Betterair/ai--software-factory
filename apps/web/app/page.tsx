import Link from "next/link";

export default function HomePage() {
  return (
    <main className="mx-auto flex min-h-screen max-w-4xl flex-col items-start justify-center gap-6 px-6 py-10">
      <h1 className="text-4xl font-bold">AI Software Factory</h1>
      <p className="text-slate-300">Phase 1 scaffold is running. Use dashboard/login/settings placeholders.</p>
      <div className="flex gap-3">
        <Link href="/dashboard" className="rounded-xl bg-cyan-400 px-4 py-2 font-semibold text-slate-950">Dashboard</Link>
        <Link href="/login" className="rounded-xl border border-white/20 px-4 py-2">Login</Link>
        <Link href="/settings" className="rounded-xl border border-white/20 px-4 py-2">Settings</Link>
      </div>
    </main>
  );
}
