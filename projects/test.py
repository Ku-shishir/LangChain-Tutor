# import streamlit as st

# st.session_state.setdefault("count", 0)

# if st.button("Increase"):
#     st.session_state.count += 1

# st.write("Count:", st.session_state.count)


st.session_state.setdefault("messages", [])

msg = st.text_input("Say something")

if st.button("Send"):
    st.session_state.messages.append(msg)

for m in st.session_state.messages:
    st.write(m)
