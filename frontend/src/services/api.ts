import axios from "axios";

const api = axios.create({ baseURL: "http://localhost:8000/api" });

export interface ActionDef {
  id: string;
  label: string;
  icon: string;
  description: string;
  hasLanguage?: boolean;
  hasQuestion?: boolean;
  hasInstruction?: boolean;
}

export async function uploadDocument(file: File) {
  const form = new FormData();
  form.append("file", file);
  const { data } = await api.post("/documents/upload", form);
  return data as { id: string; filename: string; extracted_text: string };
}

export async function processText(
  text: string,
  action: string,
  opts: { language?: string; question?: string; instruction?: string } = {}
) {
  const { data } = await api.post("/documents/process", {
    text,
    action,
    language: opts.language || "Spanish",
    question: opts.question || "",
    instruction: opts.instruction || "",
  });
  return data as { action: string; result: string };
}

export async function getActions() {
  const { data } = await api.get("/documents/actions");
  return data as ActionDef[];
}
