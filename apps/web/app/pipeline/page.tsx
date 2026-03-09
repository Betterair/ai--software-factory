"use client";

import { useEffect, useState } from "react";

import { apiGet } from "@/lib/api/client";
import type { PipelineBoardStage } from "@/lib/api/types";

export default function PipelinePage() {
  const [board, setBoard] = useState<PipelineBoardStage[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let mounted = true;

    apiGet<PipelineBoardStage[]>("/pipeline/board")
      .then((data) => {
        if (mounted) {
          setBoard(data);
          setLoading(false);
        }
      })
      .catch((err: Error) => {
        if (mounted) {
          setError(err.message);
          setLoading(false);
        }
      });

    return () => {
      mounted = false;
    };
  }, []);

  if (loading) return <main className="p-6">Loading pipeline...</main>;
  if (error) return <main className="p-6 text-red-300">Failed to load pipeline: {error}</main>;

  return (
    <main className="mx-auto max-w-7xl p-6">
      <h1 className="mb-4 text-3xl font-bold">Pipeline</h1>
      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        {board.map((stage) => (
          <section key={stage.id} className="rounded-xl border border-white/10 bg-white/5 p-4">
            <h2 className="mb-3 font-semibold" style={{ color: stage.color }}>
              {stage.name}
            </h2>
            <div className="space-y-2">
              {stage.leads.length === 0 ? (
                <div className="text-sm text-slate-400">No leads</div>
              ) : (
                stage.leads.map((lead) => (
                  <div key={lead.id} className="rounded-lg border border-white/10 bg-slate-900/40 p-3">
                    <div className="text-sm font-medium">{lead.title}</div>
                    <div className="text-xs text-slate-400">{lead.customer_name || "Unknown Customer"}</div>
                  </div>
                ))
              )}
            </div>
          </section>
        ))}
      </div>
    </main>
  );
}
