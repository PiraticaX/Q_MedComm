import React from "react";

function KeyPanel({ keyData }) {
  if (!keyData) return null;

  return (
    <div style={styles.container}>
      <h3>Quantum Key (QKD)</h3>

      <p>
        <strong>Agreement Ratio:</strong>{" "}
        {keyData.agreement_ratio}
      </p>

      <p>
        <strong>Key Length:</strong>{" "}
        {keyData.key_length}
      </p>

      <div style={styles.keyBox}>
        {keyData.shared_key.slice(0, 50).join("")}...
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
  keyBox: {
    marginTop: "10px",
    background: "#0f172a",
    padding: "10px",
    fontFamily: "monospace",
    fontSize: "12px",
    overflowX: "auto",
  },
};

export default KeyPanel;