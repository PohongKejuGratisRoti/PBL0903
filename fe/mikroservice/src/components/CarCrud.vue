<template>
  <div>
    <h2>Car CRUD</h2>

    <!-- CREATE / UPDATE FORM -->
    <div>
      <input v-model="form.carname" placeholder="Name" />
      <input v-model="form.carbrand" placeholder="Brand" />
      <input v-model="form.carmodel" placeholder="Model" />
      <input v-model="form.carprice" placeholder="Price" />

      <button @click="submit">
        {{ form.id ? "Update" : "Create" }}
      </button>

      <button v-if="form.id" @click="resetForm">
        Cancel
      </button>
    </div>

    <hr />

    <!-- LIST -->
    <button @click="fetchCars">Refresh</button>

    <table border="1" cellpadding="6">
      <thead>
        <tr>
          <th>ID</th>
          <th>Name</th>
          <th>Brand</th>
          <th>Model</th>
          <th>Price</th>
          <th>Action</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="c in cars" :key="c.id">
          <td>{{ c.id }}</td>
          <td>{{ c.carname }}</td>
          <td>{{ c.carbrand }}</td>
          <td>{{ c.carmodel }}</td>
          <td>{{ c.carprice }}</td>
          <td>
            <button @click="edit(c)">Edit</button>
            <button @click="remove(c.id)">Delete</button>
          </td>
        </tr>
      </tbody>
    </table>

    <pre>{{ error }}</pre>
  </div>
</template>

<script setup>
import { ref } from "vue";
import api, { setBaseURL } from "../services/api";

const cars = ref([]);
const error = ref("");

const form = ref({
  id: null,
  carname: "",
  carbrand: "",
  carmodel: "",
  carprice: "",
});

function resetForm() {
  form.value = {
    id: null,
    carname: "",
    carbrand: "",
    carmodel: "",
    carprice: "",
  };
}

async function fetchCars() {
  try {
    const res = await api.post("/cars/fetch");
    cars.value = res.data;
  } catch (e) {
    error.value = e.message;
  }
}

async function submit() {
  try {
    if (form.value.id) {
      await api.post("/cars/update", form.value);
    } else {
      await api.post("/cars/create", {
        carname: form.value.carname,
        carbrand: form.value.carbrand,
        carmodel: form.value.carmodel,
        carprice: form.value.carprice,
      });
    }

    resetForm();
    fetchCars();
  } catch (e) {
    error.value = e.message;
  }
}

function edit(car) {
  form.value = { ...car };
}

async function remove(id) {
  if (!confirm("Delete this car?")) return;

  try {
    await api.post("/cars/delete", { id });
    fetchCars();
  } catch (e) {
    error.value = e.message;
  }
}

// auto load
fetchCars();
</script>

<style scoped>
input {
  margin: 4px;
  padding: 4px;
}
button {
  margin: 4px;
}
table {
  margin-top: 10px;
}
pre {
  color: red;
}
</style>
