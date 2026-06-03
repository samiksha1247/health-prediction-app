def predict_health(glucose, haemoglobin, cholesterol):

    predictions = []

    if glucose > 140:
        predictions.append("High Risk of Diabetes")

    if cholesterol > 240:
        predictions.append("High Cholesterol Risk")

    if haemoglobin < 12:
        predictions.append("Possible Anemia")

    if not predictions:
        return "Healthy"

    return ", ".join(predictions)