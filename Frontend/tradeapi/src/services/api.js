import axios from "axios";

const API = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000",
  timeout: 20000,
  headers: {
    Authorization: `Bearer ${import.meta.env.VITE_API_TOKEN || "mysecretkey"}`,
  },
});

export const analyzeSector = async (sector) => {
  try {
    const response = await API.get(`/analyze/${sector}`);
    return response.data;
  } catch (error) {
    const message =
      error?.response?.data?.detail ||
      "Unable to analyze this sector right now. Please try again.";
    throw new Error(message);
  }
};