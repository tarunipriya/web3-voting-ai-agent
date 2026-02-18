import { useState } from "react";

function App() {
  const [input, setInput] = useState("");
  const [response, setResponse] = useState("");
  const [loading, setLoading] = useState(false);

  const generateContract = async () => {
    if (!input) return;

    setLoading(true);
    setResponse("");

    try {
      const res = await fetch("http://127.0.0.1:9200/ask", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          mode: "generate",
          message: input
        })
      });

      const data = await res.json();
      setResponse(data.response || JSON.stringify(data));
    } catch (error) {
      setResponse("Error connecting to backend.");
    }

    setLoading(false);
  };

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <h1>Web3 Voting AI Agent</h1>

      <textarea
        rows="4"
        cols="60"
        placeholder="Describe the voting contract you want..."
        value={input}
        onChange={(e) => setInput(e.target.value)}
      />

      <br /><br />

      <button onClick={generateContract}>
        {loading ? "Generating..." : "Generate Contract"}
      </button>

      <hr />

      <pre style={{ whiteSpace: "pre-wrap" }}>
        {response}
      </pre>
    </div>
  );
}

export default App;
