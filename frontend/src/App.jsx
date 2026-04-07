import React from "react";
import Dashboard from "./pages/Dashboard";

function App() {
  return (
    <div style={styles.app}>
      <header style={styles.header}>
        <h1>Q-MedComm</h1>
        <p>Quantum-Secure Medical Communication</p>
      </header>

      <Dashboard />
    </div>
  );
}

const styles = {
  app: {
    background: "#0f172a",
    color: "white",
    minHeight: "100vh",
    fontFamily: "Arial",
  },
  header: {
    padding: "20px",
    textAlign: "center",
    borderBottom: "1px solid #334155",
  },
};

export default App;