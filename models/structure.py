def display_list(title, items):
    st.subheader(title)

    if items:
        for item in items:
            st.write(f"• {item}")
    else:
        st.write("None identified.")