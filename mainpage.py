import streamlit as st
from file_helper import *
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="Main Page", page_icon="🏠", layout="wide",initial_sidebar_state="collapsed")

if st.query_params.get("ping") == "1":
    st.write("ok")
    st.stop()

st_autorefresh(interval=5 * 60 * 1000, key="keep_alive")

margin_r,body,margin_l = st.columns([0.4, 3, 0.4])

with body:
    menu()

    #sidebar --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    with st.sidebar:
        st.success("Select a page above.")
        
    #main page --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    st.header("About Me",divider='rainbow')

    col1, col2, col3 = st.columns([1.3 ,0.2, 1])

    with col1:
        
        st.write(info['brief'])
        st.markdown(f"###### 🇻🇳 I'm a {info['title']}")
        st.markdown(f"###### 😄 Full name: {info['fullname']}")
        st.markdown(f"###### 👉 Graduated at: {info['study']}")
        st.markdown(f"###### 📍 Location: {info['location']}")
        channel_icons = "".join(
            f'<a href="{url}" target="_blank" rel="noopener noreferrer" title="{name}" '
            f'style="color:{color}; text-decoration:none; margin-left:6px; font-size:1.15em;"><i class="{icon}"></i></a>'
            for name, icon, color, url in info['channels'])
        st.markdown('<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">\n\n'
                    f"###### 📸 Interest: {info['interest'].format(channels=channel_icons)}",
                    unsafe_allow_html=True)
        st.markdown(f"###### 👀 Linkedin: {linkedin_link}")
        
        # with open("assets/resume.pdf", "rb") as file:
        #     pdf_file = file.read()

        # st.download_button(
        #     label="Download my :blue[resume]",
        #     data=pdf_file,
        #     file_name="resume",
        #     mime="application/pdf")
        st.markdown("""
            <a href="https://docs.google.com/document/d/1KmfB0SgKI2zO4GEtd_9q8f5mJbwdgYlcLyGVxPhRjfs/edit?usp=sharing" 
            target="_blank" 
            rel="noopener noreferrer"
            style="text-decoration:none;">
                <button style="
                    background-color:#4CAF50; 
                    color:white; 
                    padding:10px 20px; 
                    border:none; 
                    border-radius:5px; 
                    cursor:pointer;
                    font-size:16px;
                ">
                    Open my resume
                </button>
            </a>
        """, unsafe_allow_html=True)


    with col3:
        st.image("assets/avt.jpg", use_column_width=True)  # full-res: width=360 made Streamlit downscale to 360px (blurry on retina)

    # skills --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    st.subheader("My :blue[skills] ⚒️",divider='rainbow') #,divider='rainbow'

    def skill_tab():
        rows,_ = len(info['skills'])//skill_col_size, skill_col_size
        skills = iter(info['skills'])
        if len(info['skills'])%skill_col_size!=0:
            rows+=1
        for x in range(rows):
            columns = st.columns(skill_col_size)
            for index_ in range(skill_col_size):
                try:
                    columns[index_].button(next(skills))
                except:
                    break
    with st.spinner(text="Loading section..."):
        skill_tab()
    footer()