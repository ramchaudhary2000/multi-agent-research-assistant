import React, { useState } from "react";
import { createRoot } from "react-dom/client";
import "./style.css";
const API = "http://127.0.0.1:8000";
const A = [
  "Planner",
  "Researcher",
  "RAG Retriever",
  "Analyst",
  "Fact Checker",
  "Critic",
  "Writer",
  "Evaluator",
];
function App() {
  const [q, setQ] = useState(
    "Compare React and Vue for large-scale applications in 2026.",
  );
  const [d, setD] = useState("");
  const [r, setR] = useState(null);
  const [l, setL] = useState(false);
  const [file, setFile] = useState("");
  async function upload(e) {
    let f = e.target.files[0];
    if (!f) return;
    let fd = new FormData();
    fd.append("file", f);
    let x = await fetch(API + "/api/upload", { method: "POST", body: fd });
    let j = await x.json();
    setD((v) => v + (v ? "\n\n" : "") + j.text);
    setFile(f.name);
  }
  async function run() {
    setL(true);
    setR(null);
    try {
      let x = await fetch(API + "/api/research", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          query: q,
          documents: d.split("\n\n").filter(Boolean),
          deep: true,
        }),
      });
      setR(await x.json());
    } catch (e) {
      setR({ error: e.message });
    }
    setL(false);
  }
  return (
    <div className="shell">
      <header>
        <div>
          <small>LLM ENGINEERING / DEEP RESEARCH</small>
          <h1>
            Research<span>OS</span>
          </h1>
          <p>Multi-Agent Research Assistant</p>
        </div>
        <div className="tags">AGENTS · RAG · TOOLS · EVAL</div>
      </header>
      <section className="hero card">
        <label>Research question</label>
        <textarea value={q} onChange={(e) => setQ(e.target.value)} />
        <div className="row">
          <label className="upload">
            ＋ Upload PDF / DOCX / TXT / MD
            <input type="file" accept=".pdf,.docx,.txt,.md" onChange={upload} />
          </label>
          {file && <em>{file} loaded</em>}
          <button onClick={run} disabled={l}>
            {l ? "Researching…" : "Start Deep Research"}
          </button>
        </div>
        <textarea
          className="docs"
          value={d}
          onChange={(e) => setD(e.target.value)}
          placeholder="Optional: paste research notes here. Separate documents with a blank line."
        />
      </section>
      <section className="card">
        <div className="sectionhead">
          <h2>Agent pipeline</h2>
          <span>LIVE WORKFLOW</span>
        </div>
        <div className="pipeline">
          {A.map((a, i) => (
            <div className="node" key={a}>
              <b>{i + 1}</b>
              <div>{a}</div>
            </div>
          ))}
        </div>
      </section>
      {r && !r.error && (
        <>
          <section className="grid">
            <div className="card">
              <div className="sectionhead">
                <h2>Execution trace</h2>
                <span>{r.events.length} STEPS</span>
              </div>
              {r.events.map((e) => (
                <div className="event">
                  <i>✓</i>
                  <strong>{e.agent}</strong>
                  <span>{e.detail}</span>
                </div>
              ))}
            </div>
            <div className="card">
              <div className="sectionhead">
                <h2>Evaluation</h2>
                <span>QUALITY</span>
              </div>
              {Object.entries(r.evaluation).map(([k, v]) => (
                <div className="metric">
                  <span>{k.replaceAll("_", " ")}</span>
                  <strong>{Math.round(v * 100)}%</strong>
                </div>
              ))}
            </div>
          </section>
          <section className="card report">
            <div className="sectionhead">
              <h2>Final research report</h2>
              <span>GROUNDED</span>
            </div>
            <pre>{r.report}</pre>
          </section>
          <section className="grid">
            <div className="card">
              <h2>Fact check</h2>
              <p>{r.fact_check}</p>
              <h2>Critic</h2>
              <p>{r.critique}</p>
            </div>
            <div className="card">
              <h2>Sources</h2>
              {r.sources.slice(0, 12).map((s, i) => (
                <div className="source">
                  <b>
                    [{i + 1}] {s.title}
                  </b>
                  <small>{s.url}</small>
                </div>
              ))}
            </div>
          </section>
        </>
      )}
      {r?.error && <div className="card error">{r.error}</div>}
    </div>
  );
}
createRoot(document.getElementById("root")).render(<App />);
