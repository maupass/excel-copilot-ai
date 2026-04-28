def build_prompt(user_input, category, language):

    formula_language = "italiano" if language == "Italiano" else "inglese"

    extra_rules = ""

    if category == "lookup":
        extra_rules = "Usa CERCA.X se possibile."
    elif category == "calcolo":
        extra_rules = "Usa SOMMA.SE o SOMMA.PIÙ.SE se necessario."
    elif category == "conteggio":
        extra_rules = "Usa CONTA.SE o CONTA.PIÙ.SE."
    elif category == "logica":
        extra_rules = "Usa la funzione SE."
    elif category == "errore":
        extra_rules = "Analizza e correggi l'errore nella formula."

    return f"""
Sei un esperto di Excel.

Categoria: {category}

Lingua formule: {formula_language}

{extra_rules}

Genera una formula Excel corretta.

Formato output:

FORMULA:
=formula

SPIEGAZIONE:
spiegazione semplice

Richiesta:
{user_input}
"""