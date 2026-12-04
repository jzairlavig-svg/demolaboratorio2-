  # 📦 AlToque · Seguimiento de pedidos importados
  
  **Tu pedido, al toque.**
  
  AlToque es una startup de Lima del sector e-commerce. Ayuda a pequeños importadores y revendedores a seguir sus pedidos traídos desde China y EE. UU.: en un solo lugar ven el saldo que falta cobrar a sus clientes y los días de demora de cada pedido, en lugar de llevarlo a mano en cuadernos o en chats de WhatsApp.
  
  ## Qué hace esta aplicación
  
  1. El usuario elige el cliente y el país de origen del pedido.
  2. Escribe el precio total, el adelanto pagado y los días estimados de llegada.
  3. Mueve la barra con los días transcurridos desde la compra.
  4. La aplicación calcula:
     - el **saldo pendiente de cobro** (precio total − adelanto), y
     - los **días de demora** (días transcurridos − días estimados).
  5. Muestra un aviso si el pedido está retrasado y una tabla resumen.
  
  Todos los datos de la aplicación son de ejemplo (hipotéticos).
  
  ## Pruébala
  
  👉 [Abrir la aplicación](https://8bdip4pqj9wfoyuah2u5bd.streamlit.app/)
  
  ## Archivos
  
  | Archivo | Para qué sirve |
  |---|---|
  | `app.py` | El código de la aplicación |
  | `requirements.txt` | Las librerías que necesita: streamlit y pandas |
  | `README.md` | Esta descripción |
  
  ## Cómo se hizo
  
  - **Lenguaje:** Python
  - **Librerías:** Streamlit (la página web) y pandas (la tabla)
  - **Publicación:** Streamlit Community Cloud
  
  ## Próximo paso
  
  Agregar el modelo de machine learning (árbol de decisión) que avisa, al registrar un pedido, si tiene riesgo de llegar con retraso. Se entrenó con el dataset público DataCo Smart Supply Chain (Constante, Silva y Pereira, 2019).
  
  ## Equipo
  
  Grupo 5 · Laboratorio Digital II: André Vega, Justin Lavi, Almendra Vasquez, María José de la Torre, Aldair Minaya y Valentino Angulo.
