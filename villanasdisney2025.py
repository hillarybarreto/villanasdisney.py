import streamlit as st
import time

st.set_page_config(page_title="Villanas de Disney Quiz 🎭", page_icon="🧙‍♀️")

st.title("🎭 Quiz: ¿Qué tanto sabes sobre las villanas de Disney?")
st.write("Responde las 5 preguntas correctamente para ganar... ¡una lluvia de 🍕!")

# Preguntas y respuestas correctas
preguntas = {
    "¿Cómo se llama la villana de 'La Sirenita'?": "Úrsula",
    "¿Quién es la malvada madrastra de Blancanieves?": "La Reina Malvada",
    "¿Cómo se llama la villana de '101 Dálmatas'?": "Cruella de Vil",
    "¿Qué villana se transforma en dragón en 'La Bella Durmiente'?": "Maléfica",
    "¿Quién quiere robar la voz de Rapunzel en 'Enredados'?": "Madre Gothel"
}

respuestas_usuario = {}
correctas = 0

with st.form("quiz_form"):
    for pregunta, respuesta_correcta in preguntas.items():
        respuesta = st.text_input(pregunta)
        respuestas_usuario[pregunta] = respuesta
    submit = st.form_submit_button("Enviar respuestas")

if submit:
    for pregunta, respuesta_correcta in preguntas.items():
        respuesta_usuario = respuestas_usuario[pregunta]
        if respuesta_usuario.strip().lower() == respuesta_correcta.lower():
            correctas += 1

    st.write(f"✅ Has respondido correctamente {correctas} de 5 preguntas.")

    if correctas == 5:
        st.success("¡Perfecto! ¡Todas correctas! 🎉")
        st.balloons()
        time.sleep(1.5)
        st.markdown("## ¡Prepárate para la lluvia de pizzas! 🍕🍕🍕")
        st.markdown(
            """
            <style>
            @keyframes pizzaRain {
                0% {transform: translateY(-100px);}
                100% {transform: translateY(100vh);}
            }

            .pizza {
                position: fixed;
                top: -100px;
                font-size: 40px;
                animation: pizzaRain 3s linear infinite;
            }
            </style>
            """ + 
            "".join([
                f'<div class="pizza" style="left: {i*10}%; animation-delay: {i*0.3}s;">🍕</div>'
                for i in range(10)
            ]),
            unsafe_allow_html=True
        )
    else:
        st.error("¡Inténtalo de nuevo! Algunas respuestas no son correctas. 😔")
