import React, { useState, useEffect } from "react";
import {
  generateKey,
  encryptFile,
  decryptData,
  fetchLogs,
} from "../services/api";

function Dashboard() {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);

  const [qkdKey, setQkdKey] = useState(null);
  const [encrypted, setEncrypted] = useState(null);
  const [decrypted, setDecrypted] = useState(null);

  const [status, setStatus] = useState("Idle");
  const [logs, setLogs] = useState([]);

  const [qber, setQber] = useState(2);
  const [security, setSecurity] = useState(100);
  const [isHovering, setIsHovering] = useState(false);

  const compromised = qber > 25;

  // Upload
  const handleUpload = (e) => {
    const f = e.target.files[0];
    setFile(f);

    const reader = new FileReader();
    reader.onload = () => setPreview(reader.result);
    reader.readAsDataURL(f);
  };

  const updateLogs = async () => {
    const res = await fetchLogs();
    setLogs(res.data.logs || []);
  };

  const handleQKD = async () => {
    const res = await generateKey();
    setQkdKey(res.data.shared_key);
    setStatus("Quantum Key Generated");
    setQber(2);
    setSecurity(100);
    updateLogs();
  };

  const handleEncrypt = async () => {
  if (!file) return alert("Upload file first");

  try {
    // 🔁 RESET SECURITY STATE
    setQber(2);                 // reset QBER
    setSecurity(100);           // restore trust
    setDecrypted(null);         // clear old output
    setStatus("Re-initializing secure channel...");

    const res = await encryptFile(file);

    setEncrypted(res.data.payload.encrypted_data);
    setStatus("🔐 New Secure Session Established");

    updateLogs();
  } catch (e) {
    console.error(e);
    setStatus("Encryption Failed");
  }
};

  const handleDecrypt = async () => {
    if (compromised) {
      setStatus("Security Compromised — Re-encrypt required");
      setSecurity(0);
      return;
    }

    const res = await decryptData();
    setDecrypted(res.data.decrypted_data);
    setStatus("Secure Transmission");
    updateLogs();
  };

  // QBER simulation
  useEffect(() => {
    let interval;
    if (isHovering) {
      interval = setInterval(() => {
        setQber((prev) => Math.min(prev + Math.random() * 2.5, 40));
      }, 500);
    }
    return () => clearInterval(interval);
  }, [isHovering]);

  useEffect(() => {
    if (qber > 25) {
      setSecurity(0);
      setStatus("SECURITY BREACH DETECTED");
    }
  }, [qber]);

  return (
    <div style={{
      ...styles.container,
      background: compromised ? "#fee2e2" : "#f1f5f9"
    }}>
      {compromised && (
        <div style={styles.alert}>
          🚨 SECURITY COMPROMISED — RE-ENCRYPT REQUIRED
        </div>
      )}

      <h1 style={styles.title}>Q-MedComm</h1>

      <div style={styles.statusRow}>
        <Status label="Status" value={status} />
        <Status label="QBER" value={`${qber.toFixed(2)}%`} />
        <Status label="Security" value={`${security}%`} />
      </div>

      <input type="file" onChange={handleUpload} style={styles.upload} />

      <div style={styles.buttons}>
        <button style={styles.btn} onClick={handleQKD}>QKD</button>
        <button style={styles.btn} onClick={handleEncrypt}>Encrypt</button>
        <button style={styles.btn} onClick={handleDecrypt}>Decrypt</button>
      </div>

      {/* Network */}
      <div
        style={{
          ...styles.network,
          borderColor: isHovering ? "#ef4444" : "#3b82f6",
          background: isHovering ? "#fee2e2" : "#e0f2fe",
        }}
        onMouseEnter={() => setIsHovering(true)}
        onMouseLeave={() => setIsHovering(false)}
      >
        Hover to Simulate Eavesdropping
      </div>

      {/* Panels */}
      <div style={styles.grid}>
        <Panel title="Original">
          {preview ? <img src={preview} style={styles.image} /> : "No file"}
        </Panel>

        <Panel title="Quantum Key">
          {qkdKey ? qkdKey.slice(0, 60).join("") : "No key"}
        </Panel>

        <Panel title="Encrypted">
          {encrypted ? encrypted.slice(0, 150) : "No data"}
        </Panel>

        <Panel title="Decrypted">
          {!compromised && decrypted ? (
            <img
              src={`data:image/png;base64,${decrypted}`}
              style={styles.image}
            />
          ) : "Unavailable"}
        </Panel>
      </div>

      <div style={styles.logs}>
        <h3>Logs</h3>
        {logs.map((l, i) => (
          <div key={i}>{l}</div>
        ))}
      </div>
    </div>
  );
}

function Panel({ title, children }) {
  return (
    <div style={styles.panel}>
      <h3 style={styles.panelTitle}>{title}</h3>
      <div style={styles.panelContent}>{children}</div>
    </div>
  );
}

function Status({ label, value }) {
  return (
    <div style={styles.statusBox}>
      <div style={styles.statusLabel}>{label}</div>
      <div style={styles.statusValue}>{value}</div>
    </div>
  );
}

const styles = {
  container: {
    padding: "20px",
    minHeight: "100vh",
    fontFamily: "Inter, sans-serif",
    color: "#0f172a",
  },
  title: {
    textAlign: "center",
    marginBottom: "15px",
  },
  statusRow: {
    display: "flex",
    gap: "10px",
    justifyContent: "space-between",
    marginBottom: "15px",
  },
  statusBox: {
    background: "#ffffff",
    padding: "10px",
    borderRadius: "8px",
    border: "1px solid #e2e8f0",
    flex: 1,
    textAlign: "center",
  },
  statusLabel: {
    fontSize: "12px",
    color: "#64748b",
  },
  statusValue: {
    fontWeight: "bold",
  },
  upload: {
    marginBottom: "10px",
  },
  buttons: {
    display: "flex",
    gap: "10px",
    marginBottom: "15px",
  },
  btn: {
    padding: "8px 12px",
    border: "none",
    background: "#3b82f6",
    color: "white",
    borderRadius: "6px",
    cursor: "pointer",
  },
  network: {
    padding: "12px",
    border: "2px dashed",
    textAlign: "center",
    marginBottom: "15px",
    borderRadius: "8px",
  },
  grid: {
    display: "grid",
    gridTemplateColumns: "1fr 1fr",
    gap: "15px",
  },
  panel: {
    background: "#ffffff",
    border: "1px solid #e2e8f0",
    borderRadius: "10px",
    padding: "10px",
    height: "220px",
  },
  panelTitle: {
    fontSize: "14px",
    marginBottom: "5px",
  },
  panelContent: {
    height: "160px",
    overflow: "auto",
    fontSize: "12px",
  },
  image: {
    width: "100%",
    height: "100%",
    objectFit: "contain",
  },
  logs: {
    marginTop: "20px",
    fontSize: "12px",
  },
  alert: {
    background: "#ef4444",
    color: "white",
    padding: "10px",
    textAlign: "center",
    marginBottom: "10px",
    borderRadius: "6px",
  },
};

export default Dashboard;