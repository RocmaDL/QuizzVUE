from flask import jsonify , abort , make_response , request, url_for
from .app import app, db
from .models import Questionnaire, Question
from flask_cors import CORS

CORS(app)

@app.route('/quiz/api/v1.0/questionnaires/', methods = ['GET'])
def afficher_questionnaires():
    res = []
    for questionnaire in Questionnaire.query.all():
        res.append(questionnaire.to_json('afficher_questionnaire', questionnaire.id))
    return jsonify(res)

@app.route('/quiz/api/v1.0/questionnaires/<int:id_questionnaire>', methods = ['GET'])
def afficher_questionnaire(id_questionnaire):
    return jsonify(Questionnaire.query.get(id_questionnaire).to_json('afficher_questions', id_questionnaire))

@app.route('/quiz/api/v1.0/questionnaires/<int:id_questionnaire>', methods = ['DELETE'])
def delete_questionnaire(id_questionnaire):
    questionnaire = Questionnaire.query.get(id_questionnaire)
    if questionnaire:
        db.session.delete(questionnaire)
        db.session.commit()
        return jsonify({'uri': url_for('afficher_questionnaires', _external=True)})
    abort(404)

@app.route('/quiz/api/v1.0/questionnaires/<int:id_questionnaire>', methods = ['PUT'])
def update_questionnaire(id_questionnaire):
    if Questionnaire.query.get(id_questionnaire) and request.json and 'name' in request.json:
        questionnaire = Questionnaire.query.get(id_questionnaire)
        questionnaire.name = request.json['name']
        db.session.commit()
        return jsonify({'uri': url_for('afficher_questionnaires', _external=True)})
    abort(404)

@app.route('/quiz/api/v1.0/questionnaires/<int:id_questionnaire>/questions/', methods = ['GET'])
def afficher_questions(id_questionnaire):
    res = []
    for question in Question.query.filter_by(questionnaire_id=id_questionnaire):
        res.append(question.to_json('afficher_questionnaire', id_questionnaire))

    return jsonify(res)

@app.route('/quiz/api/v1.0/questionnaires/<int:id_questionnaire>/questions/<int:id_question>', methods = ['GET'])
def afficher_question(id_questionnaire, id_question):
    return jsonify(Question.query.get(id_question).to_json('afficher_questionnaire', id_questionnaire))


@app.route('/quiz/api/v1.0/questionnaires/', methods = ['POST'])
def ajouter_questionnaire():
    if not request.json or not 'name' in request.json:
        abort(404)
    q = Questionnaire(request.json['name'])
    db.session.add(q)
    db.session.commit()
    return url_for('afficher_questionnaires')

@app.route('/quiz/api/v1.0/questionnaires/<int:id_questionnaire>/questions/', methods = ['POST'])
def ajouter_question(id_questionnaire):
    if not request.json or not 'title' in request.json:
        abort(404)
    print(request.json)
    q = Question(request.json['title'], "", id_questionnaire)
    db.session.add(q)
    db.session.commit()
    return url_for('afficher_questions', id_questionnaire=id_questionnaire)

@app.route('/quiz/api/v1.0/questionnaires/<int:id_questionnaire>/questions/<int:id_question>', methods = ['PUT'])
def update_question(id_questionnaire, id_question):
    if Question.query.get(id_question) and request.json and 'title' in request.json:
        question = Question.query.get(id_question)
        question.title = request.json['title']
        db.session.commit()
        return jsonify({'uri': url_for('afficher_questions', id_questionnaire=id_questionnaire, _external=True)})
    abort(404)

@app.route('/quiz/api/v1.0/questionnaires/<int:id_questionnaire>/questions/<int:id_question>', methods = ['DELETE'])
def delete_question(id_questionnaire, id_question):
    question = Question.query.get(id_question)
    if question:
        db.session.delete(question)
        db.session.commit()
        return jsonify({'uri': url_for('afficher_questions', id_questionnaire=id_questionnaire, _external=True)})
    abort(404)