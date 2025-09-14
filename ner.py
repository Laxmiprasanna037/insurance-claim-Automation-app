import spacy
nlp=spacy.load("en_core_web_sm")

def extract_entities(text):
    if not text:return {"PERSON":[],"DATE":[],"MONEY":[],"ORG":[]}
    doc=nlp(text)
    entities={"PERSON":[],"DATE":[],"MONEY":[],"ORG":[]}
    for ent in doc.ents:
        if ent.label_ in entities:
            entities[ent.label_].append(ent.text)
    return entities
