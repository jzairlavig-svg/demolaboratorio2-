# 1. Importamos las librerías: streamlit crea la página web y pandas arma la tabla
import streamlit as st
import pandas as pd

# 2. Título y descripción que ve el usuario al abrir la aplicación
st.title("📦 AlToque · Seguimiento de pedidos importados")
st.write("Tu pedido, al toque: calcula el saldo por cobrar y los días de demora. Datos de ejemplo hipotéticos.")

# 3. Campos para que el usuario escriba o elija los datos del pedido
cliente = st.selectbox("Cliente", ["Bodega Doña Rosa", "Importaciones Gamarra SAC", "Tienda Tech Miraflores"])
origen = st.selectbox("País de origen", ["China", "EE. UU."])
precio_total = st.number_input("Precio total del pedido (S/)", min_value=0.0, value=4500.0, step=100.0)
adelanto = st.number_input("Adelanto pagado por el cliente (S/)", min_value=0.0, value=1500.0, step=100.0)
dias_estimados = st.number_input("Días estimados de llegada", min_value=1, value=45, step=1)
dias_transcurridos = st.slider("Días transcurridos desde la compra", min_value=0, max_value=120, value=52)

# 4. Cálculos: saldo pendiente y días de demora (si sale negativo, se muestra 0)
saldo = max(precio_total - adelanto, 0)
demora = max(dias_transcurridos - dias_estimados, 0)

# 5. Mostramos los dos resultados principales con st.metric, lado a lado
col1, col2 = st.columns(2)
col1.metric("Saldo pendiente de cobro", f"S/ {saldo:,.2f}")
col2.metric("Días de demora", f"{demora} días")

# 6. Mensaje de alerta si el pedido está retrasado, o de tranquilidad si va a tiempo
if demora > 0:
    st.warning(f"El pedido de {cliente} desde {origen} lleva {demora} días de retraso.")
else:
    st.success(f"El pedido de {cliente} desde {origen} está dentro del plazo.")

# 7. Tabla resumen del pedido, armada con pandas y mostrada con st.dataframe
resumen = pd.DataFrame({
    "Concepto": ["Cliente", "Origen", "Precio total", "Adelanto", "Saldo pendiente", "Días de demora"],
    "Valor": [cliente, origen, f"S/ {precio_total:,.2f}", f"S/ {adelanto:,.2f}", f"S/ {saldo:,.2f}", f"{demora} días"],
})
st.dataframe(resumen, hide_index=True)
