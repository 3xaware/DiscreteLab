import streamlit as st

from modulos import conjuntos, logica, sistemas


MODULOS = {
    "Lógica proposicional": {
        "etiqueta": "Lógica",
        "mostrar": logica.mostrar,
        "descripcion": "Construye tablas de verdad y clasifica operadores y expresiones.",
        "accion": "Abrir lógica",
    },
    "Teoría de conjuntos": {
        "etiqueta": "Conjuntos",
        "mostrar": conjuntos.mostrar,
        "descripcion": "Compara colecciones, realiza operaciones y calcula cardinalidades.",
        "accion": "Abrir conjuntos",
    },
    "Sistemas numéricos": {
        "etiqueta": "Sistemas",
        "mostrar": sistemas.mostrar,
        "descripcion": "Convierte enteros y realiza operaciones entre cuatro bases.",
        "accion": "Abrir sistemas",
    },
}


def abrir_modulo(nombre):
    st.session_state["pagina"] = nombre


def mostrar_inicio():
    st.markdown("Laboratorio interactivo de Matemáticas Discretas.", text_alignment="center")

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
    centro = st.container(horizontal=True, horizontal_alignment="center")
    with centro.container(width=1040):
        st.title("DiscreteLab", anchor=False, text_alignment="center")
        with st.container(horizontal=True, horizontal_alignment="center"):
            pagina = st.segmented_control(
                "Navegación",
                ("Inicio", *MODULOS),
                default="Inicio",
                format_func=lambda nombre: (
                    MODULOS[nombre]["etiqueta"] if nombre in MODULOS else nombre
                ),
                required=True,
                key="pagina",
                label_visibility="collapsed",
                wrap=True,
            )
        if pagina == "Inicio":
            mostrar_inicio()
        else:
            MODULOS[pagina]["mostrar"]()


if __name__ == "__main__":
    main()
