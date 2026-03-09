"use client";

import { useEffect, useState } from "react";

import { apiGet } from "@/lib/api/client";
import type { Lead } from "@/lib/api/types";

export default function LeadsPage() {
  const [leads, setLeads] = useState<Lead[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let mounted = true;

    apiGet<Lead[]>("/leads")
      .then((data) => {
        if (mounted) {
          setLeads(data);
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

  if (loading) return <main className="p-6">Loading leads...</main>;
  if (error) return <main className="p-6 text-red-300">Failed to load leads: {error}</main>;

  return (
    <main className="mx-auto max-w-5xl p-6">
      <h1 className="mb-4 text-3xl font-bold">Leads</h1>
      <div className="space-y-3">
        {leads.length === 0 ? (
          <div className="rounded-xl border border-white/10 bg-white/5 p-4 text-sm text-slate-300">No leads yet.</div>
        ) : (
          leads.map((lead) => (
            <div key={lead.id} className="rounded-xl border border-white/10 bg-white/5 p-4">
              <div className="text-lg font-semibold">{lead.title}</div>
              <div className="text-sm text-slate-300">Status: {lead.status}</div>
              <div className="text-sm text-slate-400">Source: {lead.source || "-"}</div>
            </div>
          ))
        )}
      </div>
    </main>
  );
}
