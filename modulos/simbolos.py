import streamlit as st


def mostrar_simbolos(simbolos):
    with st.expander("Símbolos para copiar"):
        st.caption("Pulsa el icono junto a cada símbolo para copiarlo al portapapeles.")
        st.html("""
            <style>
                .st-key-simbolos [data-testid="stCode"] > div:has([data-testid="stElementToolbarButton"]) {
                    visibility: visible;
                    opacity: 1;
                }
                .st-key-simbolos [data-testid="stCode"] code {
                    font-size: 1.125rem;
                }
            </style>
        """)
        fila = st.container(horizontal=True, gap="xsmall", key="simbolos")
        for simbolo, nombre in simbolos.items():
            with fila.container(width=120, gap="xxsmall"):
                st.code(simbolo, language=None)
                st.caption(nombre)
