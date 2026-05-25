import streamlit as st

st.set_page_config(
    page_title="Crazy Notes",
    page_icon="🔥"
)

st.title("🔥 CRAZY QUICK NOTES")

if "notes" not in st.session_state:
    st.session_state.notes = []

note = st.text_area("Write something crazy 👀")

if st.button("Save Note 🚀"):

    if note != "":
        st.session_state.notes.append(note)
        st.success("Note Saved 🔥")

st.write("## Your Notes 📌")

for n in reversed(st.session_state.notes):

    st.markdown(f"""
    <div style="
        background:#111;
        padding:15px;
        border-radius:15px;
        margin-bottom:10px;
        color:white;
        border-left:5px solid cyan;
    ">
        {n}
    </div>
    """, unsafe_allow_html=True)