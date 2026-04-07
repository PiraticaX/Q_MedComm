import React from "react";

function AttackToggle({ onAttack }) {
  return (
    <div style={styles.container}>
      <h3>Attack Simulation</h3>

      <button style={styles.button} onClick={onAttack}>
        ⚠️ Simulate Tampering Attack
      </button>

      <p style={styles.warning}>
        This will corrupt encrypted data and test system integrity.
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
  button: {
    backgroundColor: "#ef4444",
    color: "white",
    padding: "10px",
    border: "none",
    borderRadius: "6px",
    cursor: "pointer",
  },
  warning: {
    marginTop: "10px",
    fontSize: "12px",
    color: "#f87171",
  },
};

export default AttackToggle;