import React from "react";

function MetricsPanel({ status, securityScore }) {
  return (
    <div style={styles.container}>
      <h3>System Metrics</h3>

      <p>
        <strong>Status:</strong> {status}
      </p>

      <p>
        <strong>Security Score:</strong>{" "}
        <span
          style={{
            color: securityScore === 100 ? "#22c55e" : "#ef4444",
          }}
        >
          {securityScore}%
        </span>
      </p>

      <p>
        <strong>Mode:</strong>{" "}
        {securityScore === 100 ? "Secure" : "Compromised"}
      </p>
    </div>
  );
}

const styles = {
  container: {
    background: "#1e293b",
    padding: "15px",
    borderRadius: "8px",
  },
};

export default MetricsPanel;