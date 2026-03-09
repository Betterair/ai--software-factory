export default function SettingsPage() {
  return (
    <main className="mx-auto min-h-screen max-w-3xl px-6 py-10">
      <h1 className="mb-2 text-3xl font-bold">Settings</h1>
      <p className="mb-6 text-sm text-slate-300">System settings placeholder for env, integrations, and role management.</p>
      <div className="rounded-2xl border border-white/10 bg-white/5 p-5 text-sm text-slate-200">
        <p>Phase 1 includes structure only.</p>
        <ul className="mt-3 list-disc space-y-1 pl-5 text-slate-300">
          <li>Environment configuration</li>
          <li>Integration toggles</li>
          <li>Access control options</li>
        </ul>
      </div>
    </main>
  );
}
