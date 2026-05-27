import { useState } from "react";
import MermaidDiagram from "./MermaidDiagram";

function App() {
  const [prompt, setPrompt] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [diagramType, setDiagramType] = useState("component");

  const generateUML = async () => {
    try {
      setLoading(true);
      setError("");

      const response = await fetch("http://127.0.0.1:8000/generate", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          prompt,
          diagram_types: [diagramType],
        }),
      });

      if (!response.ok) {
        throw new Error("Failed to generate UML");
      }

      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };


  return (
    <div className="container">
      <h1>Text to UML Generator</h1>

      <textarea
        rows="6"
        cols="60"
        placeholder="Describe your software system..."
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
      />

      <br />
      <br />

      <select
        value={diagramType}
        onChange={(e) => setDiagramType(e.target.value)}
      >
        <option value="component">
          Component Diagram
        </option>

        <option value="class">
          Class Diagram
        </option>

        <option value="activity">
          Activity Diagram
        </option>

        <option value="state">
          State Diagram
        </option>

        <option value="usecase">
          Use Case Diagram
        </option>

        <option value="deployment">
          Deployment Diagram
        </option>

        <option value="package">
          Package Diagram
        </option>
      </select>

      <br />
      <br />


      <button
        onClick={generateUML}
        disabled={loading}
      >
        {error && (
          <p style={{ color: "red" }}>
            {error}
          </p>
        )}
        {loading ? "Generating..." : "Generate UML"}
      </button>

      <br />
      <br />

      {result && (
        <>
          <h3>Generated Diagram</h3>

          <div className="diagram-container">
            <MermaidDiagram chart={result.mermaid} />
          </div>

          {/* <h3>Mermaid Code</h3>

          <pre>
            {result.mermaid}
          </pre> */}
        </>
      )}
    </div>
  );
}

export default App;