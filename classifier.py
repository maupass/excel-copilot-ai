CATEGORIES = {
    "lookup": ["cerca", "trova", "lookup", "tabella", "id"],
    "calcolo": ["somma", "totale", "media"],
    "conteggio": ["conta", "numero", "quanti"],
    "logica": ["se", "condizione"],
    "data": ["data", "giorni", "mesi"],
    "testo": ["unisci", "concatena", "testo"],
    "errore": ["errore", "#n/d", "non funziona"]
}


def classify_prompt(prompt):
    prompt = prompt.lower()

    for category, keywords in CATEGORIES.items():
        for word in keywords:
            if word in prompt:
                return category

    return "generico"