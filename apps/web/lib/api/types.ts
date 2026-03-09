export type Customer = {
  id: string;
  name: string;
  email?: string | null;
  phone?: string | null;
  address?: string | null;
  source?: string | null;
  notes?: string | null;
  created_at: string;
  updated_at: string;
};

export type Lead = {
  id: string;
  customer_id: string;
  title: string;
  description?: string | null;
  status: string;
  source?: string | null;
  assigned_to?: number | null;
  estimated_value?: number | null;
  created_at: string;
  updated_at: string;
};

export type PipelineBoardLead = {
  id: string;
  customer_id: string;
  customer_name?: string | null;
  title: string;
  status: string;
  source?: string | null;
  estimated_value?: number | null;
  updated_at: string;
};

export type PipelineBoardStage = {
  id: string;
  name: string;
  position: number;
  color: string;
  is_terminal: boolean;
  leads: PipelineBoardLead[];
};
