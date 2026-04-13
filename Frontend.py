import streamlit as st
import Backend

st.set_page_config(page_title="MoM Generator", layout="centered")

st.title("📝 Youtube Summary Generator against Generator Only EN Language")
st.write("Generate Highlights from YouTube video 🎥")

link = st.text_input("🔗 Enter YouTube Link")

if st.button("🚀 Generate MoM"):
    if link:
        with st.spinner("Processing... ⏳"):
            result = Backend.generate_mom(link)
            if "Error" in result or "Invalid" in result:
                st.error(result)
            else:
                st.write(result)
                st.success("Done ✅")
    else:
        st.warning("Please enter a valid YouTube link.")