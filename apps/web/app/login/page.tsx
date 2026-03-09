export default function LoginPage() {
  return (
    <main className="mx-auto flex min-h-screen max-w-md flex-col justify-center px-6 py-10">
      <h1 className="mb-2 text-3xl font-bold">Login</h1>
      <p className="mb-6 text-sm text-slate-300">Auth-ready placeholder (full auth in Phase 2).</p>
      <form className="space-y-4 rounded-2xl border border-white/10 bg-white/5 p-5">
        <label className="block text-sm">
          Email
          <input className="mt-1 w-full rounded-lg border border-white/20 bg-slate-950/40 px-3 py-2" placeholder="you@company.com" />
        </label>
        <label className="block text-sm">
          Password
          <input type="password" className="mt-1 w-full rounded-lg border border-white/20 bg-slate-950/40 px-3 py-2" placeholder="••••••••" />
        </label>
        <button type="button" className="w-full rounded-lg bg-cyan-400 px-4 py-2 font-semibold text-slate-950">Sign In</button>
      </form>
    </main>
  );
}
