<template>
  <div>
    <h2>Backend Switcher</h2>

    <select v-model="selectedService" @change="switchService">
      <option v-for="s in services" :key="s.url" :value="s.url">
        {{ s.name }}
      </option>
    </select>

    <p>Active service: {{ selectedService }}</p>

    <button @click="fetchCars">Fetch Cars</button>

    <pre>{{ result }}</pre>
  </div>
</template>

<script setup>
import { ref } from "vue";
import api, { setBaseURL } from "../services/api";


const services = [
  { name: "Service 6001", url: "http://localhost:6001" },
  { name: "Service 6002", url: "http://localhost:6002" },
  { name: "Service 6003", url: "http://localhost:6003" },
];

const selectedService = ref(services[0].url);
const result = ref("");

function switchService() {
  setBaseURL(selectedService.value);
  result.value = "";
}

async function fetchCars() {
  try {
    const res = await api.post("/cars/fetch");
    result.value = JSON.stringify(res.data, null, 2);
  } catch (err) {
    result.value = err.message;
  }
}
</script>

<style scoped>
select, button {
  margin: 5px 0;
  padding: 6px;
}
pre {
  background: #111;
  color: #0f0;
  padding: 10px;
}
</style>
