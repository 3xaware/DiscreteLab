import streamlit as st

from modulos.simbolos import mostrar_simbolos


BASES = {
    2: ("Binaria", "b"),
    8: ("Octal", "o"),
    10: ("Decimal", "d"),
    16: ("Hexadecimal", "X"),
}

OPERACIONES = {
    "+": "Suma",
    "−": "Resta",
    "×": "Multiplicación",
    "÷": "División",
}

DIGITOS = "0123456789ABCDEF"
# Dos operandos de este tamaño caben en el límite decimal de Python al multiplicar.
MAX_CARACTERES = 1000


def leer_entero(texto, base, campo="Número"):
    """Valida los dígitos y devuelve un entero independiente de la base."""
    texto = texto.strip()
    if texto.startswith("−"):
        texto = "-" + texto[1:]
    digitos = texto[1:] if texto.startswith(("+", "-")) else texto
    permitidos = DIGITOS[:base]
    permitidos += permitidos.lower()
    if not digitos or any(digito not in permitidos for digito in digitos):
        raise ValueError(f"Introduce un entero válido en base {base} en el campo «{campo}».")
    if len(texto) > MAX_CARACTERES:
        raise ValueError(f"Utiliza hasta {MAX_CARACTERES} caracteres en el campo «{campo}».")
    return int(texto, base)


def formatear_entero(numero, base):
    return format(numero, BASES[base][1])


def calcular(a, b, operador):
    """Devuelve el resultado y, en la división, el residuo."""
    match operador:
        case "+":
            return a + b, None
        case "−":
            return a - b, None
        case "×":
            return a * b, None
        case "÷":
            if b == 0:
                raise ValueError("No se puede dividir entre cero.")
            return divmod(a, b)
        case _:
            raise ValueError("Operación aritmética desconocida.")


def etiqueta_base(base):
    return f"{BASES[base][0]} ({base})"


def mostrar_representaciones(numero, residuo=None, excluir=None):
    filas = []
    for base in BASES:
        if base == excluir:
            continue
        fila = {"Sistema": etiqueta_base(base)}
        if residuo is None:
            fila["Representación"] = formatear_entero(numero, base)
        else:
            fila["Cociente"] = formatear_entero(numero, base)
            fila["Residuo"] = formatear_entero(residuo, base)
        filas.append(fila)
    st.dataframe(filas, hide_index=True)


def mostrar_conversion():
    entrada, selector = st.columns([2, 1])
    texto = entrada.text_input("Número", "1011", max_chars=MAX_CARACTERES)
    base = selector.selectbox("Base de origen", BASES, format_func=etiqueta_base)

    try:
        numero = leer_entero(texto, base)
    except ValueError as error:
        st.error(str(error))
        return

    st.subheader("Representaciones")
    mostrar_representaciones(numero)


def mostrar_aritmetica():
    primera, segunda = st.columns(2)
    texto_a = primera.text_input("Primer número", "A", max_chars=MAX_CARACTERES)
    base_a = primera.selectbox("Base del primer número", BASES, index=3, format_func=etiqueta_base)
    texto_b = segunda.text_input("Segundo número", "101", max_chars=MAX_CARACTERES)
    base_b = segunda.selectbox("Base del segundo número", BASES, format_func=etiqueta_base)
    operador = primera.selectbox(
        "Operación",
        OPERACIONES,
        format_func=lambda signo: f"{OPERACIONES[signo]} ({signo})",
    )
    base_salida = segunda.selectbox("Base de salida", BASES, index=3, format_func=etiqueta_base)
    mostrar_simbolos(OPERACIONES)

    try:
        a = leer_entero(texto_a, base_a, "Primer número")
        b = leer_entero(texto_b, base_b, "Segundo número")
        numero, residuo = calcular(a, b, operador)
    except ValueError as error:
        st.error(str(error))
        return

    st.subheader(f"Resultado en base {base_salida}")
    valor = formatear_entero(numero, base_salida)
    if residuo is None:
        st.code(valor, language=None, wrap_lines=True)
    else:
        resto = formatear_entero(residuo, base_salida)
        st.code(f"Cociente: {valor}\nResiduo: {resto}", language=None, wrap_lines=True)
        st.caption(
            "Con divmod(a, b) se cumple a = b × cociente + residuo. "
            "Si el residuo es distinto de cero, tiene el signo del divisor."
        )

    with st.expander("Ver el resultado en otras bases"):
        mostrar_representaciones(numero, residuo, excluir=base_salida)


def mostrar():
    st.header("Sistemas numéricos", anchor=False, text_alignment="center")
    st.markdown(
        "Convierte enteros o combina números escritos en distintas bases.",
        text_alignment="center",
    )
    modo = st.segmented_control(
        "Modo", ("Conversión", "Aritmética"), default="Conversión", required=True
    )
    if modo == "Conversión":
        mostrar_conversion()
    else:
        mostrar_aritmetica()
