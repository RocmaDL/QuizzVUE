<script>
export default {
  props: {
    question: Object,
  },
  data() {
    return {
      onUpdate: false,
    };
  },
  methods: {
    remove() {
      this.$emit("removeQuestion", this.question.id);
    },
    edit() {
      this.$emit("editQuestion", this.question.id, this.question.title);
      this.onUpdate = false;
    },
    update() {
      this.onUpdate = true;
    },
  },
  emits: ["removeQuestion", "editQuestion"],
};
</script>

<template>
  <div class="card mb-3">
    <div class="card-body">
      <div v-if="!onUpdate">
        <h5 class="card-title">Titre : {{ question.title }}</h5>
      </div>
      <div v-else>
        <input type="text" class="form-control mb-2" v-model="question.title" />
        <button @click="edit" class="btn btn-primary">Sauvegarder</button>
      </div>
      <p class="card-text">Type : {{ question.type }}</p>
      <button @click="remove" class="btn btn-danger me-2">Supprimer</button>
      <button @click="update" class="btn btn-warning">Modifier</button>
    </div>
  </div>
</template>

<style></style>
