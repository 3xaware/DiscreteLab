import streamlit as st

from modulos.simbolos import mostrar_simbolos


OPERACIONES = {
    "A ∪ B": "Unión",
    "A ∩ B": "Intersección",
    "A − B": "Diferencia de A respecto de B",
    "B − A": "Diferencia de B respecto de A",
    "A △ B": "Diferencia simétrica",
    "U − A": "Complemento de A",
    "U − B": "Complemento de B",
}

SIMBOLOS = {
    "∪": "Unión",
    "∩": "Intersección",
    "−": "Diferencia",
    "△": "Diferencia simétrica",
    "⊆": "Subconjunto",
    "∅": "Conjunto vacío",
}


def leer_conjunto(texto):
    elementos = (elemento.strip() for elemento in texto.split(","))
    return {elemento for elemento in elementos if elemento}


def formatear_conjunto(conjunto):
    if not conjunto:
        return "∅"
    return "{" + ", ".join(sorted(conjunto)) + "}"


def calcular(a, b, operacion, universo=None):
    match operacion:
        case "A ∪ B":
            return a | b
        case "A ∩ B":
            return a & b
        case "A − B":
            return a - b
        case "B − A":
            return b - a
        case "A △ B":
            return a ^ b
        case "U − A" | "U − B":
            conjunto = a if operacion == "U − A" else b
            if universo is None or not conjunto <= universo:
                raise ValueError("Todos los elementos del conjunto seleccionado deben pertenecer a U.")
            return universo - conjunto
        case _:
            raise ValueError("Operación de conjuntos desconocida.")


def mostrar():
    st.header("Teoría de conjuntos", anchor=False, text_alignment="center")
    st.markdown(
        "Separa los elementos con comas. Deja un campo vacío para representar ∅.",
        text_alignment="center",
    )

    primera, segunda = st.columns(2)
    a = leer_conjunto(primera.text_input("Conjunto A", "1, 2, 3"))
    b = leer_conjunto(segunda.text_input("Conjunto B", "3, 4, 5"))
    operacion = st.selectbox(
        "Operación",
        OPERACIONES,
        format_func=lambda simbolo: f"{OPERACIONES[simbolo]} ({simbolo})",
    )
    universo = None
    if operacion in ("U − A", "U − B"):
        universo = leer_conjunto(st.text_input("Conjunto universal U", "1, 2, 3, 4, 5, 6"))
    mostrar_simbolos(SIMBOLOS)

    try:
        resultado = calcular(a, b, operacion, universo)
    except ValueError as error:
        st.error(str(error))
        return

    st.subheader(f"Resultado de {operacion}")
    st.code(formatear_conjunto(resultado), language=None, wrap_lines=True)

    cardinalidades = {
        "Cardinalidad de A": len(a),
        "Cardinalidad de B": len(b),
        "Cardinalidad del resultado": len(resultado),
    }
    if universo is not None:
        cardinalidades["Cardinalidad de U"] = len(universo)
    for columna, (nombre, cantidad) in zip(st.columns(len(cardinalidades)), cardinalidades.items()):
        columna.metric(nombre, cantidad, border=True)

    a_en_b = "Sí" if a <= b else "No"
    b_en_a = "Sí" if b <= a else "No"
    st.write(f"**A ⊆ B:** {a_en_b} · **B ⊆ A:** {b_en_a}")
