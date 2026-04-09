import { useState } from "react";
import FileUpload from "./components/FileUpload";
import ResultDisplay from "./components/ResultDisplay";
import "./App.css";

export default function App() {
  const [extractedText, setExtractedText] = useState("");
  const [filename, setFilename] = useState("");

  const handleExtracted = (text: string, name: string) => {
    setExtractedText(text);
    setFilename(name);
  };

  return (
    <div className="app">
      <header className="hero">
        <h1>📋 Life Admin Assistant</h1>
        <p>Upload any document — let AI handle the boring stuff.</p>
      </header>
      <FileUpload onExtracted={handleExtracted} />
      {extractedText && <ResultDisplay extractedText={extractedText} filename={filename} />}
      <footer className="footer">Built with FastAPI + React + OpenAI</footer>
    </div>
  );
}
