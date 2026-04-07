import React from "react";

function LogsPanel({ logs }) {
  return (
    <div style={styles.container}>
      <h3>System Logs</h3>

      <div style={styles.logs}>
        {logs.length === 0 ? (
          <p>No logs yet...</p>
        ) : (
          logs.map((log, index) => (
            <div key={index} style={styles.log}>
              {log}
            </div>
          ))
        )}
      </div>
    </div>
  );
}

const styles = {
  container: {
    background: "#1e293b",
    padding: "15px",
    borderRadius: "8px",
  },
  logs: {
    maxHeight: "250px",
    overflowY: "auto",
    background: "#0f172a",
    padding: "10px",
    fontSize: "12px",
  },
  log: {
    marginBottom: "5px",
  },
};

export default LogsPanel;