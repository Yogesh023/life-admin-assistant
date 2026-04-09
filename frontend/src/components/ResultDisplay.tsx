import { useState, useEffect } from "react";
import { processText, getActions } from "../services/api";
import type { ActionDef } from "../services/api";

interface Props {
  extractedText: string;
  filename: string;
}

const LANGUAGES = [
  "Spanish", "French", "German", "Chinese", "Japanese", "Korean",
  "Arabic", "Hindi", "Portuguese", "Russian", "Italian", "Dutch",
];

export default function ResultDisplay({ extractedText, filename }: Props) {
  const [actions, setActions] = useState<ActionDef[]>([]);
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);
  const [activeAction, setActiveAction] = useState("");
  const [language, setLanguage] = useState("Spanish");
  const [question, setQuestion] = useState("");
  const [instruction, setInstruction] = useState("");
  const [copied, setCopied] = useState(false);
  const [showText, setShowText] = useState(false);

  useEffect(() => {
    getActions().then(setActions).catch(() => {});
  }, []);

  const handle = async (actionId: string) => {
    if (actionId === "qa" && !question.trim()) return;
    if (actionId === "custom" && !instruction.trim()) return;

    setLoading(true);
    setActiveAction(actionId);
    setResult("");
    setCopied(false);
    try {
      const res = await processText(extractedText, actionId, {
        language,
        question,
        instruction,
      });
      setResult(res.result);
    } catch {
      setResult("⚠️ Processing failed. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const copyResult = () => {
    navigator.clipboard.writeText(result);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="results-panel">
      {/* Extracted text toggle */}
      <div className="extracted-header" onClick={() => setShowText(!showText)}>
        <span>📄 {filename}</span>
        <span className="toggle-hint">{showText ? "▲ Hide" : "▼ Show"} extracted text</span>
      </div>
      {showText && <pre className="text-box">{extractedText}</pre>}

      {/* Action grid */}
      <h3 className="section-title">🤖 What would you like to do?</h3>
      <div className="action-grid">
        {actions.map((a) => (
          <button
            key={a.id}
            className={`action-card ${activeAction === a.id ? "active" : ""}`}
            onClick={() => handle(a.id)}
            disabled={loading}
            title={a.description}
          >
            <span className="action-icon">{a.icon}</span>
            <span className="action-label">{a.label}</span>
          </button>
        ))}
      </div>

      {/* Translate language picker */}
      <div className="input-row">
        <label>🌍 Language:</label>
        <select value={language} onChange={(e) => setLanguage(e.target.value)}>
          {LANGUAGES.map((l) => <option key={l}>{l}</option>)}
        </select>
      </div>

      {/* Q&A input */}
      <div className="input-row">
        <label>❓ Ask:</label>
        <input
          type="text"
          placeholder="Ask anything about this document…"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handle("qa")}
        />
        <button className="go-btn" onClick={() => handle("qa")} disabled={loading || !question.trim()}>Go</button>
      </div>

      {/* Custom prompt */}
      <div className="input-row">
        <label>⚙️ Custom:</label>
        <input
          type="text"
          placeholder="Your own instruction, e.g. 'List all names mentioned'"
          value={instruction}
          onChange={(e) => setInstruction(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handle("custom")}
        />
        <button className="go-btn" onClick={() => handle("custom")} disabled={loading || !instruction.trim()}>Go</button>
      </div>

      {/* Loading */}
      {loading && (
        <div className="loading-bar">
          <div className="loading-bar-inner" />
        </div>
      )}

      {/* Result */}
      {result && (
        <div className="result-section">
          <div className="result-header">
            <h3>✨ Result</h3>
            <button className="copy-btn" onClick={copyResult}>
              {copied ? "✓ Copied!" : "📋 Copy"}
            </button>
          </div>
          <pre className="text-box result">{result}</pre>
        </div>
      )}
    </div>
  );
}
