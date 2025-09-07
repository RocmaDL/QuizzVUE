<script>
export default {
  data() {
    return {
      editing: false,
    };
  },

  props: {
    questionnaire: Object,
    active: {
      type: Boolean,
      default: false,
    },
  },

  methods: {
    remove: function () {
      this.$emit("removeQuestionnaire", { id: this.questionnaire.id });
    },
    edit: function () {
      if (!this.editing) {
        this.editing = true;
      } else {
        this.editing = false;
        this.$emit("editQuestionnaire", {
          id: this.questionnaire.id,
          name: this.questionnaire.name,
        });
      }
    },
  },
  emits: ["removeQuestionnaire", "editQuestionnaire"],
};
</script>

<template>
  <div :class="['card mb-3', { 'border border-dark': active }]">
    <div class="card-body">
      <input v-if="editing" type="text" v-model="questionnaire.name" />
      <h5 v-else class="card-title">{{ questionnaire.name }}</h5>
      <button @click="remove" class="btn btn-danger me-2">Supprimer</button>
      <button @click="edit" class="btn btn-warning">Modifier</button>
    </div>
  </div>
</template>

<style></style>
