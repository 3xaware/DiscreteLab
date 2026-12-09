import streamlit as st

from modulos import conjuntos, logica, sistemas


MODULOS = {
    "Lógica proposicional": {
        "mostrar": logica.mostrar,
        "descripcion": "Construye tablas de verdad y clasifica operadores y expresiones.",
        "accion": "Abrir lógica",
    },
    "Teoría de conjuntos": {
        "mostrar": conjuntos.mostrar,
        "descripcion": "Compara colecciones, realiza operaciones y calcula cardinalidades.",
        "accion": "Abrir conjuntos",
    },
    "Sistemas numéricos": {
        "mostrar": sistemas.mostrar,
        "descripcion": "Convierte enteros y realiza operaciones entre cuatro bases.",
        "accion": "Abrir sistemas",
    },
}


def abrir_modulo(nombre):
    st.session_state["pagina"] = nombre


def mostrar_inicio():
    st.title("DiscreteLab")
    st.write("Laboratorio interactivo de Matemáticas Discretas.")

    for columna, (nombre, modulo) in zip(st.columns(3), MODULOS.items()):
        with columna, st.container(border=True, height="stretch"):
            st.subheader(nombre)
            st.write(modulo["descripcion"])
            st.button(
                modulo["accion"],
                icon=":material/arrow_forward:",
                icon_position="right",
                on_click=abrir_modulo,
                args=(nombre,),
                width="stretch",
            )


def main():
    st.set_page_config(page_title="DiscreteLab", layout="wide")
    with st.sidebar:
        st.title("DiscreteLab")
        st.caption("Matemáticas Discretas · v1.0")
        pagina = st.radio(
            "Navegación",
            ("Inicio", *MODULOS),
            key="pagina",
            label_visibility="collapsed",
        )

    with st.container(width=1080):
        if pagina == "Inicio":
            mostrar_inicio()
        else:
            MODULOS[pagina]["mostrar"]()


if __name__ == "__main__":
    main()
