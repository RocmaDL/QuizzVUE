from .app import app, db
from .models import *

@app.cli.command()
def syncdb():
    db.drop_all()
    db.create_all()
    
    # Création des questionnaires
    q1 = Questionnaire("test")
    q2 = Questionnaire("Questionnaire 2")
    q3 = Questionnaire("Questionnaire 3")
    
    db.session.add(q1)
    db.session.add(q2)
    db.session.add(q3)
    
    # Ajout des questions au questionnaire 1
    q1.questions.append(Question(title="Question 1.1", questionType="Type A", questionnaire_id=q1.id))
    q1.questions.append(Question(title="Question 1.2", questionType="Type B", questionnaire_id=q1.id))
    
    # Ajout des questions au questionnaire 2
    q2.questions.append(Question(title="Question 2.1", questionType="Type A", questionnaire_id=q2.id))
    q2.questions.append(Question(title="Question 2.2", questionType="Type B", questionnaire_id=q2.id))
    
    # Ajout des questions au questionnaire 3
    q3.questions.append(Question(title="Question 3.1", questionType="Type A", questionnaire_id=q3.id))
    q3.questions.append(Question(title="Question 3.2", questionType="Type B", questionnaire_id=q3.id))
    
    db.session.commit()

