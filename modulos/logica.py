from itertools import product
from operator import and_, eq, not_, or_, xor
from string import ascii_letters

import pandas as pd
import streamlit as st

from modulos.simbolos import mostrar_simbolos


OPERADORES = {
    "¬": ("Negación", not_, "Invierte el valor de P."),
    "∧": ("Conjunción", and_, "Es verdadera cuando ambas variables son verdaderas."),
    "∨": ("Disyunción", or_, "Es verdadera cuando al menos una variable es verdadera."),
    "⊕": ("Disyunción exclusiva", xor, "Es verdadera cuando exactamente una variable es verdadera."),
    "→": ("Implicación", lambda p, q: not p or q, "Solo es falsa cuando P es verdadera y Q es falsa."),
    "↔": ("Bicondicional", eq, "Es verdadera cuando ambas variables tienen el mismo valor."),
}

PRIORIDAD = {"↔": 1, "→": 2, "∨": 3, "⊕": 4, "∧": 5}
ALIAS = {"<->": "↔", "->": "→", "|": "∨", "^": "⊕", "&": "∧", "!": "¬"}
MAX_CARACTERES = 160
MAX_VARIABLES = 4

CLASIFICACIONES = {
    "Tautología": "El resultado es verdadero en todas las filas.",
    "Contradicción": "El resultado es falso en todas las filas.",
    "Contingencia": "El resultado es verdadero en algunas filas y falso en otras.",
}


def analizar_expresion(texto):
    """Devuelve el árbol de la expresión y las variables en orden de aparición."""
    if len(texto) > MAX_CARACTERES:
        raise ValueError(f"Escribe una expresión de hasta {MAX_CARACTERES} caracteres.")
    for alias, simbolo in ALIAS.items():
        texto = texto.replace(alias, simbolo)

    tokens = iter("".join(texto.split()))
    actual = next(tokens, "")
    variables = {}
    if not actual:
        raise ValueError("Escribe una expresión, por ejemplo (P ∧ Q) → R.")

    def avanzar():
        nonlocal actual
        anterior = actual
        actual = next(tokens, "")
        return anterior

    def leer_operando():
        if actual == "¬":
            avanzar()
            return ("¬", leer_operando())
        if actual == "(":
            avanzar()
            rama = leer_expresion()
            if actual != ")":
                raise ValueError("Se esperaba un paréntesis de cierre «)».")
            avanzar()
            return rama
        if actual and actual in ascii_letters:
            variable = avanzar().upper()
            variables[variable] = None
            return variable
        raise ValueError("Se esperaba una variable de una letra, una negación o un paréntesis.")

    def leer_expresion(prioridad_minima=1):
        izquierda = leer_operando()
        while PRIORIDAD.get(actual, 0) >= prioridad_minima:
            operador = avanzar()
            prioridad = PRIORIDAD[operador]
            # La implicación agrupa hacia la derecha. Los demás operadores, hacia la izquierda.
            derecha = leer_expresion(prioridad if operador == "→" else prioridad + 1)
            izquierda = (operador, izquierda, derecha)
        return izquierda

    arbol = leer_expresion()
    if actual:
        raise ValueError(f"Símbolo inesperado «{actual}». Revisa los operadores y paréntesis.")
    if len(variables) > MAX_VARIABLES:
        raise ValueError(f"Usa hasta {MAX_VARIABLES} variables distintas.")
    return arbol, tuple(variables)


def evaluar(arbol, valores, pasos):
    """Evalúa un árbol y registra cada operación en orden de cálculo."""
    if isinstance(arbol, str):
        return arbol, valores[arbol]

    operador, *operandos = arbol
    partes = [evaluar(operando, valores, pasos) for operando in operandos]
    etiquetas, argumentos = zip(*partes)
    if operador == "¬":
        etiqueta = f"¬{etiquetas[0]}"
    else:
        etiqueta = f"({etiquetas[0]} {operador} {etiquetas[1]})"
    resultado = OPERADORES[operador][1](*argumentos)
    pasos[etiqueta] = resultado
    return etiqueta, resultado


def tabla_verdad(arbol, variables):
    filas = []
    for combinacion in product((True, False), repeat=len(variables)):
        valores = dict(zip(variables, combinacion))
        pasos = {}
        etiqueta, resultado = evaluar(arbol, valores, pasos)
        pasos.pop(etiqueta, None)
        filas.append({**valores, **pasos, "Resultado": resultado})
    return etiqueta, filas


def clasificar(filas):
    resultados = [fila["Resultado"] for fila in filas]
    if all(resultados):
        return "Tautología"
    if any(resultados):
        return "Contingencia"
    return "Contradicción"


def mostrar():
    st.header("Lógica proposicional", anchor=False, text_alignment="center")
    st.markdown(
        "Evalúa una proposición para todas sus combinaciones de verdad.",
        text_alignment="center",
    )
    modo = st.segmented_control(
        "Modo", ("Operador básico", "Expresión compuesta"), default="Operador básico", required=True
    )
    mostrar_simbolos({simbolo: datos[0] for simbolo, datos in OPERADORES.items()})

    if modo == "Operador básico":
        operador = st.selectbox(
            "Operador",
            OPERADORES,
            index=4,
            format_func=lambda simbolo: f"{OPERADORES[simbolo][0]} ({simbolo})",
        )
        variables = ("P",) if operador == "¬" else ("P", "Q")
        arbol = (operador, *variables)
        st.caption(OPERADORES[operador][2])
    else:
        texto = st.text_input(
            "Expresión",
            "(P ∧ Q) → R",
            max_chars=MAX_CARACTERES,
            help="Usa hasta cuatro letras distintas. Puedes escribir `!` por ¬, `&` por ∧, "
            "`|` por ∨, `^` por ⊕, `->` por → y `<->` por ↔.",
        )
        try:
            arbol, variables = analizar_expresion(texto)
        except ValueError as error:
            st.error(str(error))
            return

    etiqueta, filas = tabla_verdad(arbol, variables)
    clasificacion = clasificar(filas)
    st.subheader("Tabla de verdad")
    st.caption(f"{etiqueta} · V = verdadero, F = falso.")
    tabla = pd.DataFrame(filas).map(lambda valor: "V" if valor else "F")
    st.dataframe(tabla, height="content", hide_index=True)
    st.success(f"**{clasificacion}** · {CLASIFICACIONES[clasificacion]}")
