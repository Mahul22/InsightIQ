import { useState } from "react";
import axios from "axios";
import Plot from "react-plotly.js";
import { Activity, BarChart3, BrainCircuit, FileUp, Sparkles, Database, ShieldCheck } from "lucide-react";

const api = axios.create({ baseURL: import.meta.env.VITE_API_BASE_URL || "http://localhost:8000" });

export default function App() {
  const [file, setFile] = useState(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [profile, setProfile] = useState(null);
  const [charts, setCharts] = useState([]);
  const [report, setReport] = useState("");
  const [sessionId, setSessionId] = useState("");

  async function uploadAndAnalyze() {
    if (!file) return;
    setBusy(true); setError(""); setReport(""); setProfile(null); setCharts([]);
    try {
      const form = new FormData();
      form.append("file", file);
      const uploaded = await api.post("/api/upload", form, {
        headers: { "Content-Type": "multipart/form-data" }
      });
      setSessionId(uploaded.data.session_id);
      setProfile(uploaded.data.profile);
      setCharts(uploaded.data.charts);
      const analysis = await api.post(`/api/analyze/${uploaded.data.session_id}`);
      setReport(analysis.data.report);
    } catch (e) {
      setError(e.response?.data?.detail || e.message || "Something went wrong.");
    } finally { setBusy(false); }
  }

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand"><span className="brand-mark"><BarChart3 size={20}/></span><span>INSIGHT<span className="brand-accent">IQ</span></span></div>
        <div className="side-label">WORKSPACE</div>
        <div className="nav-item active"><Activity size={17}/> Overview</div>
        <div className="nav-item"><Database size={17}/> Data analysis</div>
        <div className="side-note"><ShieldCheck size={17}/><span>API credentials stay on the backend.</span></div>
        <div className="sidebar-bottom">AI DATA INTELLIGENCE<br/><span>Early access · v0.1</span></div>
      </aside>

      <main className="main">
        <header className="topbar"><div><span className="eyebrow">DATA WORKSPACE</span><h1>Analytics overview</h1></div><div className="status"><span className="status-dot"/> SYSTEM READY</div></header>

        <section className="hero">
          <div><div className="eyebrow light">YOUR DATA, UNDERSTOOD</div><h2>Turn raw data into<br/><em>clear decisions.</em></h2><p>Upload a CSV. InsightIQ profiles your dataset, computes meaningful statistics and uses AI to explain the findings.</p></div>
          <div className="hero-icon"><BrainCircuit size={76} strokeWidth={1.1}/><Sparkles className="spark" size={24}/></div>
        </section>

        <section className="upload-card">
          <div className="section-heading"><div><span className="eyebrow">01 / DATA SOURCE</span><h3>Upload your dataset</h3><p>CSV format · Maximum 25 MB in this starter</p></div><FileUp size={25}/></div>
          <label className="dropzone">
            <input type="file" accept=".csv,text/csv" onChange={e => setFile(e.target.files?.[0] || null)}/>
            <FileUp size={30}/><strong>{file ? file.name : "Choose a CSV file"}</strong>
            <span>{file ? `${(file.size / 1024 / 1024).toFixed(2)} MB selected` : "or drag a file here (use the file picker)"}</span>
          </label>
          <div className="upload-actions"><span className="muted">Your dataset is processed by the backend.</span><button disabled={!file || busy} onClick={uploadAndAnalyze}>{busy ? "Analysing…" : "Run AI analysis"} <span>→</span></button></div>
          {error && <div className="error">{error}</div>}
        </section>

        {profile && <>
          <section className="metrics">
            <Metric label="TOTAL RECORDS" value={profile.rows.toLocaleString()} note="Rows loaded"/>
            <Metric label="DATA FIELDS" value={profile.columns} note={`${profile.numeric_column_count} numerical`}/>
            <Metric label="DUPLICATE ROWS" value={profile.duplicate_rows.toLocaleString()} note="Exact row duplicates"/>
            <Metric label="CHARTS GENERATED" value={charts.length} note="Interactive visualisations"/>
          </section>
          <section className="panel">
            <div className="section-heading"><div><span className="eyebrow">02 / DATA QUALITY</span><h3>Dataset profile</h3><p>{profile.filename}</p></div><Database size={22}/></div>
            <div className="table-wrap"><table><thead><tr><th>Column</th><th>Type</th><th>Missing</th><th>Missing %</th><th>Unique</th></tr></thead><tbody>{profile.columns_profile.map(c=><tr key={c.name}><td>{c.name}</td><td>{c.dtype}</td><td>{c.missing.toLocaleString()}</td><td>{c.missing_percent}%</td><td>{c.unique.toLocaleString()}</td></tr>)}</tbody></table></div>
          </section>
          <section className="chart-section"><div className="section-heading"><div><span className="eyebrow">03 / EXPLORATION</span><h3>Visual analysis</h3><p>Explore distributions and relationships in your data.</p></div><BarChart3 size={22}/></div><div className="chart-grid">{charts.map((c,i)=><div className="chart-card" key={i}><Plot data={c.figure.data} layout={{...c.figure.layout, autosize:true, paper_bgcolor:"rgba(0,0,0,0)", plot_bgcolor:"rgba(0,0,0,0)", font:{color:"#cbd5e1"}, margin:{l:45,r:20,t:55,b:55}}} config={{responsive:true,displayModeBar:true}} style={{width:"100%",height:"340px"}} useResizeHandler/></div>)}</div></section>
          <section className="panel report"><div className="section-heading"><div><span className="eyebrow">04 / AI INTERPRETATION</span><h3>Analyst report</h3><p>Gemini interpretation of Python-computed results · Session {sessionId.slice(0,8)}</p></div><Sparkles size={22}/></div><pre>{report || "Generating report…"}</pre></section>
        </>}
        <footer>INSIGHTIQ <span>·</span> Built for evidence-led analysis</footer>
      </main>
    </div>
  );
}

function Metric({label,value,note}) {
  return <div className="metric-card"><span>{label}</span><strong>{value}</strong><small>{note}</small></div>;
}
