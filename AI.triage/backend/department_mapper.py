def map_department(risk, symptoms):
    if risk == 2:
        return "Emergency"
    if "chest" in symptoms:
        return "Cardiology"
    if "head" in symptoms:
        return "Neurology"
    return "General Medicine"
