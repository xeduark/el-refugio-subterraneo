import streamlit as st
import pandas as pd

st.title("El Refugio Subterráneo")
st.subheader("Materia: Lengua Materna")

st.markdown("### 👥 Integrantes del grupo")
st.write("""
- Jorge Eduardo Muñoz Quintero
- Luis Miguel Sanchez Rendón
- Leidy Yurany Henao  
""")

personas = [
    "Médico (45)",
    "Enfermero (24)",
    "Ama de casa (45)",
    "Bebé (Down)",
    "Abogado (60)",
    "Mujer 25 (ex-alcohólica)",
    "Anciano (80)",
    "Jardinero (35)",
    "Hombre de negocios",
    "Farmacéutica (34, SIDA)",
    "Cantante (45)",
    "Prostituta (35)",
    "Físico nuclear",
    "Fanático religioso (21)",
    "Hombre homosexual (40)"
]

seleccion = st.multiselect("Elige 5 personas:", personas)

if len(seleccion) == 5:
    # Contar mujeres y hombres
    mujeres = sum([
        "Mujer" in p or "Farmacéutica" in p or "Ama" in p or "Prostituta" in p
        for p in seleccion
    ])
    hombres = 5 - mujeres

    # Tamaño efectivo
    Ne = (4 * hombres * mujeres) / (hombres + mujeres)
    st.metric("Tamaño efectivo (Ne)", round(Ne, 2))

    # Capacidad reproductiva
    if mujeres >= 3:
        st.success("✔ Alta capacidad de repoblación")
    else:
        st.warning("⚠ Baja capacidad reproductiva")

    # Simulación de endogamia
    generaciones = range(1,6)
    F = [1 - (1 - (1/(2*Ne)))**t for t in generaciones]
    df = pd.DataFrame({"Generación": generaciones, "Endogamia": F})
    st.line_chart(df.set_index("Generación"))

    # Conclusión dinámica según selección
    st.subheader("Conclusión")
    if mujeres >= 3 and "Jardinero (35)" in seleccion and "Enfermero (24)" in seleccion:
        st.success("""
        La elección prioriza supervivencia, reproducción y conocimientos técnicos.
        Esta combinación retrasa la endogamia y asegura cuidados médicos y comida.
        """)
    elif mujeres >= 3:
        st.warning("""
        Buena capacidad de repoblación, pero faltan especialistas técnicos.
        """)
    elif mujeres < 3:
        st.error("""
        La selección tiene riesgo reproductivo alto. Se priorizó más la técnica que la repoblación.
        """)

    # Frase final siempre visible
    st.markdown("## 🧠 Conclusión final")
    st.markdown("### *No elegimos a las mejores personas, elegimos al grupo más viable.*")
else:
    st.info("Selecciona exactamente 5 personas para ver el análisis completo.")