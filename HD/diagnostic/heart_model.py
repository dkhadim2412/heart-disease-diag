import pickle

def prediction_model(X):
    model_path = '/home/dkhadim/Bureau/DIC1_GIT/Apprentissage automatique/HD/diagnostic/heart_model.pkl'
    extraTree = pickle.load(open(model_path, 'rb'))
    prediction = extraTree.predict(X)
    prediction_proba = (extraTree.predict_proba(X))*100
    result = {
        'prediction': prediction,
        'prediction_proba':prediction_proba
    }
    return result