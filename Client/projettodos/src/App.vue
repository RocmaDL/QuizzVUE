<script>
import Question from "./components/Question.vue";
import Questionnaire from "./components/Questionnaire.vue";

let data = {
  questionnaires: [],
  questions: [],
  idCurrentQuestionnaire: null,
  title: "Mes Questionnaires",
  newQuestionnaire: "",
  newQuestion: "",
};

export default {
  data() {
    return data;
  },
  components: {
    Question,
    Questionnaire,
  },
  methods: {
    selectQuestionnaire: function (id) {
      this.idCurrentQuestionnaire = id;
      fetch(
        "http://127.0.0.1:5000/quiz/api/v1.0/questionnaires/" +
          this.idCurrentQuestionnaire +
          "/questions"
      )
        .then((res) => res.json())
        .then((data) => {
          this.questions = data;
        });
    },
    getQuestionnaires: function () {
      fetch("http://127.0.0.1:5000/quiz/api/v1.0/questionnaires/", {
        method: "GET",
        headers: { "Content-Type": "application/json" },
      })
        .then((res) => res.json())
        .then((data) => {
          this.questionnaires = data;
          console.log(this.questionnaires);
        });
    },
    getQuestions: function (id) {
      fetch(
        "http://127.0.0.1:5000/quiz/api/v1.0/questionnaires/" +
          id +
          "/questions/",
        {
          method: "GET",
          headers: { "Content-Type": "application/json" },
        }
      )
        .then((res) => res.json())
        .then((data) => {
          this.questions = data;
        });
    },
    addQuestionnaire: function () {
      if (this.newQuestionnaire.trim() === "") return;
      fetch("http://127.0.0.1:5000/quiz/api/v1.0/questionnaires/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: this.newQuestionnaire }),
      }).then(() => {
        this.newQuestionnaire = "";
        this.getQuestionnaires();
      });
    },
    removeQuestionnaire: function ($emits) {
      let newList = [];
      fetch("http://127.0.0.1:5000/quiz/api/v1.0/questionnaires/" + $emits.id, {
        headers: {
          Accept: "application/json",
          "Content-Type": "application/json",
        },
        method: "DELETE",
      }).then(() => {
        this.getQuestionnaires();
      });
    },
    editQuestionnaire: function ($emits) {
      fetch("http://127.0.0.1:5000/quiz/api/v1.0/questionnaires/" + $emits.id, {
        headers: {
          Accept: "application/json",

          "Content-Type": "application/json",
        },

        method: "PUT",

        body: JSON.stringify({ name: $emits.name }),
      }).then(() => {
        this.getQuestionnaires();
      });
    },
    editQuestion: function (id, newTitle) {
      fetch(
        "http://127.0.0.1:5000/quiz/api/v1.0/questionnaires/" +
          this.idCurrentQuestionnaire +
          "/questions/" +
          id,
        {
          method: "PUT",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ title: newTitle }),
        }
      ).then(() => {
        this.getQuestions(this.idCurrentQuestionnaire);
      });
    },
    removeQuestion: function (id) {
      fetch(
        "http://127.0.0.1:5000/quiz/api/v1.0/questionnaires/" +
          this.idCurrentQuestionnaire +
          "/questions/" +
          id,
        {
          method: "DELETE",
        }
      ).then(() => {
        this.getQuestions(this.idCurrentQuestionnaire);
      });
    },
    addQuestion: function () {
      if (this.newQuestion.trim() === "") return;
      fetch(
        "http://127.0.0.1:5000/quiz/api/v1.0/questionnaires/" +
          this.idCurrentQuestionnaire +
          "/questions/",
        {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ title: this.newQuestion, type: "" }),
        }
      ).then(() => {
        this.getQuestions(this.idCurrentQuestionnaire);
        this.newQuestion = "";
      });
    },
  },

  mounted() {
    fetch("http://127.0.0.1:5000/quiz/api/v1.0/questionnaires/")
      .then((res) => res.json())
      .then((data) => {
        this.questionnaires = data;
        if (data.length > 0) {
          this.selectQuestionnaire(data[0].id);
        }
      });
  },
};
</script>

<template>
  <div class="container">
    <div class="row align-items-start">
      <div
        class="col-md-6"
        style="max-height: 80vh; overflow-y: auto; max-width: 45vw"
      >
        <h2>Mes Questionnaires</h2>
        <div class="input-group my-3">
          <input
            type="text"
            v-model="newQuestionnaire"
            class="form-control"
            placeholder="Nouveau questionnaire"
          />
          <button @click="addQuestionnaire" class="btn btn-success">
            Ajouter Questionnaire
          </button>
        </div>
        <div class="list-group">
          <div
            v-for="questionnaire in questionnaires"
            :key="questionnaire.id"
            @click="selectQuestionnaire(questionnaire.id)"
            style="cursor: pointer"
          >
            <Questionnaire
              :questionnaire="questionnaire"
              :active="questionnaire.id == idCurrentQuestionnaire"
              @removeQuestionnaire="removeQuestionnaire"
              @editQuestionnaire="editQuestionnaire"
            />
          </div>
        </div>
      </div>
      <div
        class="col-md-6"
        style="max-height: 80vh; overflow-y: auto; max-width: 45vw"
      >
        <h2>Mes Questions</h2>
        <div class="input-group my-3">
          <input
            type="text"
            v-model="newQuestion"
            class="form-control"
            placeholder="Nouvelle question"
          />
          <button @click="addQuestion" class="btn btn-success">
            Ajouter Question
          </button>
        </div>
        <div class="list-group">
          <div
            v-for="question in questions"
            :key="question.id"
            class="list-group-item"
          >
            <Question
              :question="question"
              @editQuestion="editQuestion"
              @removeQuestion="removeQuestion"
            />
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
