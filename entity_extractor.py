import spacy

# load biomedical model
nlp = spacy.load("en_core_sci_sm")

def extract_entities(text):

    doc = nlp(text)

    entities = []

    for ent in doc.ents:

        term = ent.text.lower()

        # remove unnecessary words
        if term not in ["patient", "doctor", "hospital"]:
            entities.append(ent.text)

    # remove duplicates
    entities = list(set(entities))

    return entities