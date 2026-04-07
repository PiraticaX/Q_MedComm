import React from "react";

function ScenarioFlow({ status }) {
  const steps = [
    "Idle",
    "Quantum key generated",
    "File encrypted",
    "Data transmitted",
    "Data received",
    "Decryption complete",
  ];

  return (
    <div style={styles.container}>
      <div style={styles.node}>🏥 Hospital A</div>

      <div style={styles.pipeline}>
        {steps.map((step, index) => {
          const isActive = status === step;

          return (
            <div
              key={index}
              style={{
                ...styles.step,
                backgroundColor: isActive ? "#22c55e" : "#334155",
                boxShadow: isActive
                  ? "0 0 12px #22c55e"
                  : "none",
                transform: isActive ? "scale(1.1)" : "scale(1)",
              }}
            >
              {step}
            </div>
          );
        })}
      </div>

      <div style={styles.node}>🏥 Hospital B</div>
    </div>
  );
}

const styles = {
  container: {
    display: "flex",
    alignItems: "center",
    justifyContent: "space-between",
    gap: "10px",
  },
  node: {
    padding: "12px",
    backgroundColor: "#1e293b",
    borderRadius: "10px",
    fontWeight: "bold",
    boxShadow: "0 0 10px rgba(0,0,0,0.5)",
  },
  pipeline: {
    display: "flex",
    gap: "8px",
    flexWrap: "wrap",
    justifyContent: "center",
  },
  step: {
    padding: "10px",
    borderRadius: "8px",
    fontSize: "12px",
    color: "white",
    transition: "all 0.3s ease",
  },
};