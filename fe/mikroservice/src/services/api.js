import axios from "axios";

let baseURL = "http://localhost:6001";

const api = axios.create({
  baseURL,
  headers: {
    "Content-Type": "application/json",
  },
});

export function setBaseURL(url) {
  baseURL = url;
  api.defaults.baseURL = url;
}

export default api;
