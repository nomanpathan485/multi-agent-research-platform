
import { useEffect, useRef, useState } from "react";
import "./App.css";

function App() {
  const [topic, setTopic] = useState("");
  const [loading, setLoading] = useState(false);
  const [elapsedSeconds, setElapsedSeconds] = useState(0);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const resultsRef = useRef(null);

  const [history, setHistory] = useState([]);
  const loadHistory = async () => {
    try {
      const response = await fetch("https://multi-agent-research-platform-6j89.onrender.com/api/history");

      if (!response.ok) {
        throw new Error("Could not load research history");
      }

      const data = await response.json();
      setHistory(data);
    } catch (err) {
      setError(err.message);
    }
  };
  const [savedReports, setSavedReports] = useState([]);
  const loadSavedReports = async () => {
    try {
      const response = await fetch("https://multi-agent-research-platform-6j89.onrender.com/api/saved");

      if (!response.ok) {
        throw new Error("Could not load saved reports");
      }

      const data = await response.json();
      setSavedReports(data);
    } catch (err) {
      setError(err.message);
    }
  };
  const [activeTab, setActiveTab] = useState("workspace");

  useEffect(() => {
    if (!loading) return undefined;

    const timerId = window.setInterval(() => {
      setElapsedSeconds((seconds) => seconds + 1);
    }, 1000);

    return () => window.clearInterval(timerId);
  }, [loading]);

  useEffect(() => {
    if (result && activeTab === "workspace") {
      resultsRef.current?.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }, [result, activeTab]);

  const handleResearch = async () => {
    if (!topic.trim()) return;

    setElapsedSeconds(0);
    setLoading(true);
    setError("");
    setResult(null);
    setActiveTab("workspace");

    try {
      const response = await fetch("https://multi-agent-research-platform-6j89.onrender.com/api/research", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic }),
      });

      if (!response.ok) {
        const data = await response.json();
        throw new Error(data.detail || "Research request failed");
      }

      const data = await response.json();

      setResult(data);
      setHistory((previous) => [
        { ...data, id: Date.now() },
        ...previous,
      ]);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleNewResearch = () => {
    setTopic("");
    setResult(null);
    setError("");
    setActiveTab("workspace");
  };

  
  const handleSaveReport = async () => {
    if (!result?.id) {
      setError("Please generate a report first.");
      return;
    }

    try {
      const response = await fetch(
        `https://multi-agent-research-platform-6j89.onrender.com/api/save/${result.id}`,
        { method: "PUT" }
      );

      if (!response.ok) {
        throw new Error("Could not update saved report");
      }

      setResult((previous) => ({
        ...previous,
        is_saved: previous.is_saved ? 0 : 1,
      }));

      await loadSavedReports();
      setError("");
    } catch (err) {
      setError(err.message);
    }
  };


  const openReport = (report) => {
    setResult(report);
    setTopic(report.topic);
    setError("");
    setActiveTab("workspace");
  };

  return (
    <div className="app">
      <aside className="sidebar">
        <h2>ResearchAI</h2>

        <button className="new-research" onClick={handleNewResearch}>
          + New Research
        </button>

        <p className="sidebar-label">WORKSPACE</p>

        <button
          className={`sidebar-item ${activeTab === "history" ? "active" : ""}`}
          onClick={() => {
            setActiveTab("history");
            loadHistory();
          }}
        >
          Research History ({history.length})
        </button>

        <button
          className={`sidebar-item ${activeTab === "saved" ? "active" : ""}`}
          onClick={() => {
            setActiveTab("saved");
            loadSavedReports();
          }}
        >
          Saved Reports ({savedReports.length})
        </button>

        <div className="sidebar-footer">
          Multi-Agent Research System
        </div>
      </aside>

      <main className="main">
        <header className="topbar">
          <span>Research Workspace</span>
          <span className="status">● System Online</span>
        </header>

        {activeTab === "workspace" && (
          <>
            <section className="hero">
              <span className="tag">AI-POWERED RESEARCH</span>

              <h1>What do you want to research?</h1>

              <p>
                Let your AI agents search, analyze and generate detailed
                research reports.
              </p>

              <div className="search-box">
                <input
                  type="text"
                  placeholder="Enter your research topic..."
                  value={topic}
                  onChange={(e) => setTopic(e.target.value)}
                  onKeyDown={(e) => {
                    if (e.key === "Enter" && !loading) handleResearch();
                  }}
                />

                <button
                  disabled={!topic.trim() || loading}
                  onClick={handleResearch}
                >
                  {loading ? "Researching..." : "Start Research →"}
                </button>
              </div>

              <div className="agents">
                <div className="agent-card">🔎 <span>Search Agent</span></div>
                <div className="agent-card">🌐 <span>Scraping Agent</span></div>
                <div className="agent-card">✍️ <span>Writer Agent</span></div>
                <div className="agent-card">🧠 <span>Critic Agent</span></div>
              </div>

              {loading && (
                <div className="loading-state" role="status" aria-live="polite">
                  <span className="loading-spinner" aria-hidden="true" />
                  <div>
                    <p className="loading-title">Research in progress</p>
                    <p>
                      Searching sources, extracting content, and writing your
                      report. This may take a few minutes.
                    </p>
                    <p className="loading-time" aria-hidden="true">
                      Time elapsed: {Math.floor(elapsedSeconds / 60)}m{" "}
                      {String(elapsedSeconds % 60).padStart(2, "0")}s
                    </p>
                  </div>
                </div>
              )}
            </section>

            {error && <p className="error">{error}</p>}

            {result && (
              <section className="results" ref={resultsRef}>
                <div className="result-header">
                  <div>
                    <h2>Research Report</h2>
                    <p>Topic: {result.topic}</p>
                  </div>

                  <button onClick={handleSaveReport}>
                    {result?.is_saved ? "Unsave Report" : "Save Report"}
                  </button>
                </div>

                <pre>{result.report}</pre>

                <h2>Critic Feedback</h2>
                <pre>{result.critic_report}</pre>
              </section>
            )}
          </>
        )}

        {activeTab === "history" && (
          <section className="results">
            <h1>Research History</h1>

            {history.length === 0 ? (
              <p>No research history yet. Start your first research!</p>
            ) : (
              history.map((item) => (
                <button
                  className="report-item"
                  key={item.id}
                  onClick={() => openReport(item)}
                >
                  {item.topic}
                </button>
              ))
            )}
          </section>
        )}

        {activeTab === "saved" && (
          <section className="results">
            <h1>Saved Reports</h1>

            {savedReports.length === 0 ? (
              <p>No saved reports yet. Generate and save a report first.</p>
            ) : (
              savedReports.map((item) => (
                <button
                  className="report-item"
                  key={item.id}
                  onClick={() => openReport(item)}
                >
                  {item.topic}
                </button>
              ))
            )}
          </section>
        )}
      </main>
    </div>
  );
}

export default App;
