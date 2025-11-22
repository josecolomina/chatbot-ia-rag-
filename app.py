import streamlit as st
from rag_core import get_qa_chain

st.set_page_config(page_title="Asistente IA", page_icon="🤖")

st.title("Asistente Inteligente (RAG)")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chain" not in st.session_state:
    try:
        st.session_state.chain = get_qa_chain()
    except Exception as e:
        st.error(f"Error initializing RAG chain: {e}. Make sure you have run ingest.py and have a valid .env file.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Escribe tu pregunta aquí..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        if "chain" in st.session_state and st.session_state.chain:
            response_container = st.empty()
            try:
                response = st.session_state.chain.invoke({"input": prompt})
                answer = response["answer"]
                response_container.markdown(answer)
                
                st.session_state.messages.append({"role": "assistant", "content": answer})
                
                with st.expander("Fuentes"):
                    for i, doc in enumerate(response["context"]):
                        st.write(f"Fuente {i+1}: {doc.metadata.get('source', 'Desconocido')}")
                        st.caption(doc.page_content[:200] + "...")
            except Exception as e:
                st.error(f"Error generating response: {e}")
        else:
            st.error("El sistema no está listo. Verifica la configuración.")
