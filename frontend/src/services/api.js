import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:8000/api",
});

export const generateKey = () => API.post("/generate-key");
export const encryptFile = (file) => {
  const formData = new FormData();
  formData.append("file", file);
  return API.post("/encrypt", formData);
};
export const transmitData = () => API.post("/transmit");
export const receiveData = () => API.post("/receive");
export const decryptData = () => API.post("/decrypt");
export const attackTamper = () => API.post("/attack/tamper");
export const fetchLogs = () => API.get("/logs");