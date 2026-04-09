import { useRef, useState, DragEvent } from "react";
import { uploadDocument } from "../services/api";

interface Props {
  onExtracted: (text: string, filename: string) => void;
}

export default function FileUpload({ onExtracted }: Props) {
  const inputRef = useRef<HTMLInputElement>(null);
  const [uploading, setUploading] = useState(false);
  const [dragOver, setDragOver] = useState(false);

  const handleFile = async (file: File) => {
    setUploading(true);
    try {
      const res = await uploadDocument(file);
      onExtracted(res.extracted_text, res.filename);
    } catch {
      alert("Upload failed. Is the backend running?");
    } finally {
      setUploading(false);
    }
  };

  const onDrop = (e: DragEvent) => {
    e.preventDefault();
    setDragOver(false);
    const file = e.dataTransfer.files[0];
    if (file) handleFile(file);
  };

  return (
    <div
      className={`drop-zone ${dragOver ? "drag-over" : ""} ${uploading ? "uploading" : ""}`}
      onDragOver={(e) => { e.preventDefault(); setDragOver(true); }}
      onDragLeave={() => setDragOver(false)}
      onDrop={onDrop}
      onClick={() => !uploading && inputRef.current?.click()}
    >
      <input
        ref={inputRef}
        type="file"
        accept="image/*,application/pdf,.xlsx,.xls,.docx,.doc,.csv,.txt"
        hidden
        onChange={(e) => e.target.files?.[0] && handleFile(e.target.files[0])}
      />
      {uploading ? (
        <div className="upload-spinner">
          <div className="spinner" />
          <p>Extracting text…</p>
        </div>
      ) : (
        <>
          <span className="drop-icon">📁</span>
          <p className="drop-title">Drop your document here</p>
          <p className="drop-sub">or click to browse — images, PDFs, Excel, Word, CSV</p>
        </>
      )}
    </div>
  );
}
