def resume_loader_prompt(file_path):
    with open(file_path, "r",encoding = "utf-8") as f:
        prompt = f.read()
    return prompt    

def display_list(st, title, items):
    """
    Display a list of items in Streamlit.
    """

    st.subheader(title)

    if items:
        for item in items:
            st.write(f"• {item}")
    else:
        st.write("None identified.")
        
        