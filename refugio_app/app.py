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
        "Mujer" in p or "Farmacéutica" in p or "Ama" in p or "Prostituta" in p or "Cantante" in p
        for p in seleccion
    ])
    hombres = 5 - mujeres

    # Tamaño efectivo con protección
    if hombres == 0 or mujeres == 0:
        Ne = 0
    else:
        Ne = (4 * hombres * mujeres) / (hombres + mujeres)

    st.metric("Tamaño efectivo (Ne)", round(Ne, 2))

    # Evaluación reproductiva
    st.subheader("Análisis reproductivo")

    if mujeres == 0:
        st.error("❌ No hay mujeres. La población no puede reproducirse.")
    elif hombres == 0:
        st.error("❌ No hay hombres. La población no puede reproducirse.")
    elif mujeres == 1:
        st.error("❌ Solo hay una mujer. Alto riesgo de colapso poblacional.")
    elif mujeres == 2:
        st.warning("⚠ Capacidad reproductiva limitada. Crecimiento lento.")
    elif mujeres == 3:
        st.success("✔ Balance óptimo para supervivencia y reproducción.")
    elif mujeres == 4:
        st.warning("⚠ Poca diversidad genética masculina. Riesgo de endogamia.")
    elif mujeres == 5:
        st.error("❌ No hay hombres. No hay reproducción.")

    # Simulación de endogamia (solo si es viable)
    if Ne > 0:
        generaciones = range(1, 6)
        F = [1 - (1 - (1/(2*Ne)))**t for t in generaciones]
        df = pd.DataFrame({"Generación": generaciones, "Endogamia": F})
        st.line_chart(df.set_index("Generación"))
    else:
        st.info("No se puede calcular endogamia sin población reproductiva.")

    # Evaluación de habilidades clave
    st.subheader("Evaluación de habilidades")

    if "Médico (45)" not in seleccion:
        st.warning("⚠ No hay médico en el grupo.")
    else:
        st.success("✔ Hay atención médica disponible.")

    if "Jardinero (35)" not in seleccion:
        st.warning("⚠ No hay experto en cultivo/alimentos.")
    else:
        st.success("✔ Producción de alimentos asegurada.")

    if "Enfermero (24)" not in seleccion:
        st.info("ℹ Falta apoyo en cuidados básicos de salud.")

    # Conclusión dinámica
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
    elif mujeres < 3 and mujeres > 0:
        st.error("""
        La selección tiene riesgo reproductivo alto. Se priorizó más la técnica que la repoblación.
        """)
    else:
        st.error("""
        Grupo inviable para la supervivencia a largo plazo.
        """)

    # Frase final
    st.markdown("## 🧠 Conclusión final")
    st.markdown("### *No elegimos a las mejores personas, elegimos al grupo más viable.*")

else:
    st.info("Selecciona exactamente 5 personas para ver el análisis completo.")