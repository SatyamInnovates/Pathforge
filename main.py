from groq import Groq
import os
import streamlit as st
import json
import html
from dotenv import load_dotenv
import base64
load_dotenv()


st.set_page_config(
    page_title="PathForge",
    page_icon="⚔️",
    layout="wide"
)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))



if "step" not in st.session_state:
    st.session_state.step = 1

if "screen" not in st.session_state:
    st.session_state.screen = "home"

if "selected_option" not in st.session_state:
    st.session_state.selected_option = None
if "request_count" not in st.session_state:
    st.session_state.request_count = 0

MAX_REQUESTS = 3

if "current_phase" not in st.session_state:
    st.session_state.current_phase = 0

if "current_step" not in st.session_state:
    st.session_state.current_step = 0


st.markdown("""
<style>




/* MAIN APP */
.stApp{
    background-color: #f9fafb;
    background-image: radial-gradient(#e5e7eb 1px, transparent 1px);
    background-size: 24px 24px;
}

/* REMOVE STREAMLIT PADDING */

.block-container{
    padding-top: 0rem;
    padding-left: 1.5rem;
    padding-right: 1.5rem;
}

/* TOP TEXT */

.top-text{
    font-size: 14px;
    letter-spacing: 4px;
    color: #333;
    margin-bottom: 40px;
}

/* TITLE */

.question-title{
    font-size: 52px;
    font-weight: 800;
    line-height: 1.1;
    margin-bottom: 50px;
    color: black;
    padding-left: 0px;
    text-align: center;
}

/* OPTION BUTTONS */

div.stButton > button{

    width: 100%;

    height: 64px;

    background: rgba(255,255,255,0.82);

    border: 1px solid rgba(0,0,0,0.22);

    border-radius: 0px;

    color: #111;

    font-size: 10px;

    font-weight: 500;

    text-align: left;

    padding-left: 16px;

    transition: all 0.18s ease;

    box-shadow: none;

    backdrop-filter: blur(4px);
}

#start-btn-wrapper button{

    background: black;

    color: white;

    font-size: 20px;

    font-weight: 700;

    border: none;

    border-radius: 10px;

    height: 70px;
}

#start-btn-wrapper button:hover{
    background: #374151;
    transform: translateY(-2px);
}
            
/* HOVER EFFECT */

div.stButton > button:hover{
    border-color: #111827;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
    transform: translateY(-2px);
    color: #000000;
}
            
div.stButton > button:focus{
    background: #f3f4f6 !important;
    border: 2px solid #111827 !important;
    color: #000 !important;
    transform: translateY(0px);
}     
                     
div.stButton > button:active {
    background: #f3f4f6 !important;
    color: #000 !important;
    border: 2px solid #111827 !important;
} 
/* NEXT BUTTON */

.next-btn div.stButton > button{
    background: #9c9c9c;
    color: white;
    font-weight: 700;
    letter-spacing: 2px;
}

/* BACK BUTTON */

.back-btn div.stButton > button{
    background: white;
    color: black;
    font-weight: 700;
    letter-spacing: 2px;
}
}
.primary-btn div.stButton > button {
    background: #111827;
    color: #ffffff;
}
.primary-btn div.stButton > button:hover {
    background: #374151;
    color: #ffffff;
}
/* REMOVE DEFAULT STREAMLIT STUFF */

#MainMenu{
    visibility: hidden;
}

footer{
    visibility: hidden;
}

header{
    visibility: hidden;
}
            
/* TEXT INPUT */
.stTextInput input{
    background: #ffffff !important;
    color: #111827 !important;
    border: 1px solid #e5e7eb !important;
    border-radius: 12px !important;
    padding: 16px !important;
    font-size: 16px !important;
    box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05) !important;
}

/* PLACEHOLDER */

.stTextInput input::placeholder{

    color: #666 !important;
}
            
</style>
            
           
""", unsafe_allow_html=True)

def go_home():

    st.session_state.step = 1
    st.session_state.screen = "home"

    for key in [
        "q1","q2","q3","q4",
        "q5","q6","q7","q8"
    ]:
        st.session_state.pop(key, None)
    st.rerun()

def select_option(value):
    st.session_state.selected_option = value


def next_step():
    st.session_state.step += 1
    st.session_state.selected_option = None


def prev_step():
    if st.session_state.step > 1:
        st.session_state.step -= 1
        st.session_state.selected_option = None
        st.rerun()

if st.session_state.screen == "home":

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown("""
    <div style='font-size:90px;font-weight:900;color:black;text-align:center;margin-top: -100px;'>
    PATHFORGE
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style='font-size:20px;margin-top:20px;color:black;text-align:center;margin-top: -35px;'>
    Your personalized coding roadmap powered by AI
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div style='font-size:30px;margin-top:20px;color:black;text-align:center;margin-top: -1px;'>
    Answer 8 questions and get your starting roadmaps in just 30sec
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br><br><br>", unsafe_allow_html=True)

    col = st.columns([1,2,1])[1]  # middle column

    with col:
        st.markdown("<div id='start-btn-wrapper'>", unsafe_allow_html=True)

        if st.button("START →", key="start_btn", use_container_width=True):
            st.session_state.pop("roadmap", None)
            st.session_state.screen = "questions"
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

        if st.button("Previous Roadmaps", use_container_width=True):
            if "roadmap" in st.session_state:
                st.session_state.screen = "roadmap"
                st.rerun()
            else:
                st.warning("No roadmap created yet.")
            st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown(
            """
            <div style="
                background-color:#f9fafb;
                border:1px solid #e5e7eb;
                border-radius:16px;
                padding:30px 20px;
                margin-top:40px;
                box-shadow:0 6px 12px rgba(0,0,0,0.08);
                text-align:center;
            ">
                <h3 style="color:#111827; font-size:24px; font-weight:800; margin-bottom:25px;">
                    ⚔️ How PathForge Works
                </h3>
                <div style="display:flex; justify-content:space-evenly; align-items:center; flex-wrap:wrap;">
                    <div style="flex:1; min-width:200px; margin:10px;">
                        <div style="font-size:22px; font-weight:700; color:#111827;">1️⃣</div>
                        <div style="font-size:16px; color:#374151;">Answer 8 quick questions</div>
                    </div>
                    <div style="flex:1; min-width:200px; margin:10px;">
                        <div style="font-size:22px; font-weight:700; color:#111827;">2️⃣</div>
                        <div style="font-size:16px; color:#374151;">AI generates your roadmap</div>
                    </div>
                    <div style="flex:1; min-width:200px; margin:10px;">
                        <div style="font-size:22px; font-weight:700; color:#111827;">3️⃣</div>
                        <div style="font-size:16px; color:#374151;">Follow step‑by‑step guidance</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.markdown(
            """
            <div style="
                margin-top:30px;
                background-color:#111827;
                color:#ffffff;
                border-radius:12px;
                padding:20px;
                text-align:center;
                box-shadow:0 4px 8px rgba(0,0,0,0.15);
            ">
                <h4 style="font-size:20px; font-weight:700; margin-bottom:10px;">
                    🚀 Beginner‑Friendly & Built for You
                </h4>
                <p style="font-size:16px; line-height:1.6; color:#e5e7eb;">
                    Many beginners feel confused and overwhelmed when starting their coding journey.<br>
                    PathForge makes it simple — just click, answer, and start building your first project.<br>
                    No pressure, no chaos — just clear direction and progress.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.markdown(
    """
    <div style="
        margin-top:30px;
        background:linear-gradient(135deg, #111827, #1f2937);
        color:#ffffff;
        border-radius:14px;
        padding:25px;
        text-align:center;
        box-shadow:0 6px 12px rgba(0,0,0,0.2);
    ">
        <h4 style="font-size:22px; font-weight:800; margin-bottom:12px;">
            🌱 Beginner Level — Start Without Fear
        </h4>
        <p style="font-size:16px; line-height:1.6; color:#e5e7eb;">
            Many beginners get confused and overwhelmed when learning to code.<br>
            PathForge keeps it simple: just click, answer, and begin your journey.<br>
            No prior experience needed — this roadmap is built for absolute beginners.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

    
elif st.session_state.screen == "questions":
    if st.session_state.step == 1:

        st.markdown("""
        <div class='top-text'>
        QUESTION 01 / 07
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='question-title'>
        What do you want to build?
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:

            if st.button("□ Website", use_container_width=True):
                select_option("Website")

            if st.button("□ AI Tool", use_container_width=True):
                select_option("AI Tool")

            if st.button("□ Dashboard", use_container_width=True):
                select_option("Dashboard")

            if st.button("□ Simple utility tool", use_container_width=True):
                select_option("Simple utility tool")

        with col2:

            if st.button("□ Mobile App", use_container_width=True):
                select_option("Mobile App")

            if st.button("□ Game", use_container_width=True):
                select_option("Game")

            if st.button("□ Automation Script", use_container_width=True):
                select_option("Automation Script")

            if st.button("□ CRUD App", use_container_width=True):
                select_option("CRUD App")

        st.markdown("<br><br>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1,3,1])

        with col1:
            if st.button("← BACK", use_container_width=True):
                st.session_state.screen = "home"
                st.rerun()
        with col3:
            if st.button("NEXT →", use_container_width=True):

                if st.session_state.selected_option:

                    st.session_state.q1 = st.session_state.selected_option

                    next_step()

                    st.rerun()



    elif st.session_state.step == 2:
        if st.session_state.q1 == "Website":
            st.markdown("""
            <div class='top-text'>
            QUESTION 02 / 07
            </div>
            """, unsafe_allow_html=True)

            st.markdown("""
            <div class='question-title'>
            What have you learned?
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:

                if st.button("Nothing", use_container_width=True):
                    select_option("Nothing")

                if st.button("HTML", use_container_width=True):
                    select_option("HTML")

                if st.button("CSS basics",use_container_width=True):
                    select_option("CSS basics")

            with col2:

                if st.button("JavaScript", use_container_width=True):
                    select_option("JavaScript")

                if st.button("Built websites before", use_container_width=True):
                    select_option("Built websites before")

            st.markdown("<br><br>", unsafe_allow_html=True)

            col1, col2, col3 = st.columns([1,3,1])

            with col1:
                if st.button("← BACK", use_container_width=True):
                    prev_step()

            with col3:
                if st.button("NEXT →", use_container_width=True):

                    if st.session_state.selected_option:

                        st.session_state.q2 = st.session_state.selected_option

                        next_step()

                        st.rerun()

        elif st.session_state.q1 == "Mobile App":
            st.markdown("""
                <div class='top-text'>
                QUESTION 02 / 07
                </div>
                """, unsafe_allow_html=True)

            st.markdown("""
            <div class='question-title'>
            What have you learned?
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:

                if st.button("Nothing", use_container_width=True):
                    select_option("Nothing")

                if st.button("Python-Kivy", use_container_width=True):
                    select_option("Python-Kivy")

                if st.button("Java-Kotlin", use_container_width=True):
                    select_option("Java-Kotlin")
            with col2:

                if st.button("Flutter", use_container_width=True):
                    select_option("Flutter")

                if st.button("Built apps before", use_container_width=True):
                    select_option("Built apps before")

            st.markdown("<br><br>", unsafe_allow_html=True)

            col1, col2, col3 = st.columns([1,3,1])

            with col1:
                if st.button("← BACK", use_container_width=True):
                    prev_step()

            with col3:
                if st.button("NEXT →", use_container_width=True):

                    if st.session_state.selected_option:

                        st.session_state.q2 = st.session_state.selected_option

                        next_step()

                        st.rerun() 

        elif st.session_state.q1 == "AI Tool":
            st.markdown("""
                <div class='top-text'>
                QUESTION 02 / 07
                </div>
                """, unsafe_allow_html=True)

            st.markdown("""
            <div class='question-title'>
            What have you learned?
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:

                if st.button("Nothing", use_container_width=True):
                    select_option("Nothing")

                if st.button("Python Basics", use_container_width=True):
                    select_option("Python Basics")

                if st.button("Python intermediate", use_container_width=True):
                    select_option("Python intermediate")
            with col2:

                if st.button("Built ML projects", use_container_width=True):
                    select_option("Built ML projects")

                if st.button("Used AI APIs", use_container_width=True):
                    select_option("Used AI APIs")

            st.markdown("<br><br>", unsafe_allow_html=True)

            col1, col2, col3 = st.columns([1,3,1])

            with col1:
                if st.button("← BACK", use_container_width=True):
                    prev_step()

            with col3:
                if st.button("NEXT →", use_container_width=True):

                    if st.session_state.selected_option:

                        st.session_state.q2 = st.session_state.selected_option

                        next_step()

                        st.rerun()              

        elif st.session_state.q1 == "Game":
            st.markdown("""
                <div class='top-text'>
                QUESTION 02 / 07
                </div>
                """, unsafe_allow_html=True)

            st.markdown("""
            <div class='question-title'>
            What have you learned?
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:

                if st.button("Nothing", use_container_width=True):
                    select_option("Nothing")

                if st.button("Python Basics", use_container_width=True):
                    select_option("Python Basics")

                if st.button("Unity-C#", use_container_width=True):
                    select_option("Unity-C#")
            with col2:

                if st.button("Godot", use_container_width=True):
                    select_option("Godot")

                if st.button("Built games before", use_container_width=True):
                    select_option("Built games before")

            st.markdown("<br><br>", unsafe_allow_html=True)

            col1, col2, col3 = st.columns([1,3,1])

            with col1:
                if st.button("← BACK", use_container_width=True):
                    prev_step()

            with col3:
                if st.button("NEXT →", use_container_width=True):

                    if st.session_state.selected_option:

                        st.session_state.q2 = st.session_state.selected_option

                        next_step()

                        st.rerun()

        elif st.session_state.q1 == "Automation Script":
            st.markdown("""
                <div class='top-text'>
                QUESTION 02 / 07
                </div>
                """, unsafe_allow_html=True)

            st.markdown("""
            <div class='question-title'>
            What have you learned?
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:

                if st.button("Nothing", use_container_width=True):
                    select_option("Nothing")

                if st.button("Python Basics", use_container_width=True):
                    select_option("Python Basics")

                if st.button("File handling", use_container_width=True):
                    select_option("File handling")
            with col2:

                if st.button("Web scraping", use_container_width=True):
                    select_option("Web scraping")

                if st.button("Built scripts before", use_container_width=True):
                    select_option("Built scripts before")

            st.markdown("<br><br>", unsafe_allow_html=True)

            col1, col2, col3 = st.columns([1,3,1])

            with col1:
                if st.button("← BACK", use_container_width=True):
                    prev_step()

            with col3:
                if st.button("NEXT →", use_container_width=True):

                    if st.session_state.selected_option:

                        st.session_state.q2 = st.session_state.selected_option

                        next_step()

                        st.rerun()

        elif st.session_state.q1 == "CRUD App":
            st.markdown("""
            <div class='top-text'>
            QUESTION 02 / 07
            </div>
            """, unsafe_allow_html=True)

            st.markdown("""
            <div class='question-title'>
            What have you learned?
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:

                if st.button("Nothing", use_container_width=True):
                    select_option("Nothing")

                if st.button("Python basics", use_container_width=True):
                    select_option("Python basics")

                if st.button("Built CRUD apps before",use_container_width=True):
                    select_option("Built CRUD apps before")

            with col2:

                if st.button("JavaScript", use_container_width=True):
                    select_option("JavaScript")

                if st.button("Database basics", use_container_width=True):
                    select_option("Database basics")

            st.markdown("<br><br>", unsafe_allow_html=True)

            col1, col2, col3 = st.columns([1,3,1])

            with col1:
                if st.button("← BACK", use_container_width=True):
                    prev_step()

            with col3:
                if st.button("NEXT →", use_container_width=True):

                    if st.session_state.selected_option:

                        st.session_state.q2 = st.session_state.selected_option

                        next_step()

                        st.rerun()

        elif st.session_state.q1 == "Dashboard":
            st.markdown("""
            <div class='top-text'>
            QUESTION 02 / 07
            </div>
            """, unsafe_allow_html=True)

            st.markdown("""
            <div class='question-title'>
            What have you learned?
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:

                if st.button("Nothing", use_container_width=True):
                    select_option("Nothing")

                if st.button("Python basics", use_container_width=True):
                    select_option("Python basics")

                if st.button("Built small tools",use_container_width=True):
                    select_option("Built small tools")

            with col2:

                if st.button("File handling", use_container_width=True):
                    select_option("File handling")

                if st.button("Automation basics", use_container_width=True):
                    select_option("Automation basics")

            st.markdown("<br><br>", unsafe_allow_html=True)

            col1, col2, col3 = st.columns([1,3,1])

            with col1:
                if st.button("← BACK", use_container_width=True):
                    prev_step()

            with col3:
                if st.button("NEXT →", use_container_width=True):

                    if st.session_state.selected_option:

                        st.session_state.q2 = st.session_state.selected_option

                        next_step()

                        st.rerun()

        elif st.session_state.q1 == "Simple utility tool":
            st.markdown("""
            <div class='top-text'>
            QUESTION 02 / 07
            </div>
            """, unsafe_allow_html=True)

            st.markdown("""
            <div class='question-title'>
            What have you learned?
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:

                if st.button("Nothing", use_container_width=True):
                    select_option("Nothing")

                if st.button("Python basics", use_container_width=True):
                    select_option("Python basics")

                if st.button("Built small tools",use_container_width=True):
                    select_option("Built small tools")

            with col2:

                if st.button("File handling", use_container_width=True):
                    select_option("File handling")

                if st.button("Automation basics", use_container_width=True):
                    select_option("Automation basics")

            st.markdown("<br><br>", unsafe_allow_html=True)

            col1, col2, col3 = st.columns([1,3,1])

            with col1:
                if st.button("← BACK", use_container_width=True):
                    prev_step()

            with col3:
                if st.button("NEXT →", use_container_width=True):

                    if st.session_state.selected_option:

                        st.session_state.q2 = st.session_state.selected_option

                        next_step()

                        st.rerun() 

        elif st.session_state.q1 == "Dashboard":
            st.markdown("""
            <div class='top-text'>
            QUESTION 02 / 07
            </div>
            """, unsafe_allow_html=True)

            st.markdown("""
            <div class='question-title'>
            What have you learned?
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:

                if st.button("Nothing", use_container_width=True):
                    select_option("Nothing")

                if st.button("HTML/CSS", use_container_width=True):
                    select_option("HTML/CSS")

                if st.button("Built dashboards before",use_container_width=True):
                    select_option("Built dashboards before")

            with col2:

                if st.button("JavaScript", use_container_width=True):
                    select_option("JavaScript")

                if st.button("Python", use_container_width=True):
                    select_option("Python")

            st.markdown("<br><br>", unsafe_allow_html=True)

            col1, col2, col3 = st.columns([1,3,1])

            with col1:
                if st.button("← BACK", use_container_width=True):
                    prev_step()

            with col3:
                if st.button("NEXT →", use_container_width=True):

                    if st.session_state.selected_option:

                        st.session_state.q2 = st.session_state.selected_option

                        next_step()

                        st.rerun()      
                                         

    elif st.session_state.step == 3:

        st.markdown("""
        <div class='top-text'>
        QUESTION 03 / 07
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='question-title'>
        How many hours can you work daily?
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:

            if st.button("□ Less than 1 Hour", use_container_width=True):
                select_option("Less than 1 Hour")

            if st.button("□ 2-4 Hours", use_container_width=True):
                select_option("2-4 Hours")

        with col2:

            if st.button("□ 1-2 Hours", use_container_width=True):
                select_option("1-2 Hours")

            if st.button("□ 4+ Hours", use_container_width=True):
                select_option("4+ Hours")

        st.markdown("<br><br>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1,3,1])

        with col1:
            if st.button("← BACK", use_container_width=True):
                prev_step()

        with col3:
            if st.button("NEXT →", use_container_width=True):

                if st.session_state.selected_option:

                    st.session_state.q3 = st.session_state.selected_option

                    next_step()

                    st.rerun()






    elif st.session_state.step == 4:

        st.markdown("""
        <div class='top-text'>
        QUESTION 04 / 07
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='question-title'>
        What is your end profession/
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:

            if st.button("Get a job as a developer", use_container_width=True):
                select_option("Get a job as a developer")

            if st.button("Build my own startup", use_container_width=True):
                select_option("Build my own startup")
            if st.button("Build a specific project", use_container_width=True):
                select_option("Build a specific project")                

        with col2:

            if st.button("Freelancing", use_container_width=True):
                select_option("Freelancing")

            if st.button("Just learning for fun", use_container_width=True):
                select_option("Just learning for fun")

        st.markdown("<br><br>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1,3,1])

        with col1:
            if st.button("← BACK", use_container_width=True):
                prev_step()

        with col3:
            if st.button("NEXT →", use_container_width=True):

                if st.session_state.selected_option:

                    st.session_state.q4 = st.session_state.selected_option

                    next_step()

                    st.rerun()


    elif st.session_state.step == 5:

        st.markdown("""
        <div class='top-text'>
        QUESTION 05 / 07
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='question-title'>
        what is your target timeline?
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:

            if st.button("1 month", use_container_width=True):
                select_option("1 month")

            if st.button("3 month", use_container_width=True):
                select_option("3 month")
               

        with col2:

            if st.button("1 year", use_container_width=True):
                select_option("1 year")

            if st.button("no deadline", use_container_width=True):
                select_option("no deadline")

        st.markdown("<br><br>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1,3,1])

        with col1:
            if st.button("← BACK", use_container_width=True):
                prev_step()

        with col3:
            if st.button("NEXT →", use_container_width=True):

                if st.session_state.selected_option:

                    st.session_state.q5 = st.session_state.selected_option

                    next_step()

                    st.rerun()

    elif st.session_state.step == 6:

        st.markdown("""
        <div class='top-text'>
        QUESTION 06 / 07
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='question-title'>
        Do you prefer building projects or solving problems?
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:

            if st.button("Building projects", use_container_width=True):
                select_option("Building projects")

            if st.button("Solving problems like DSA", use_container_width=True):
                select_option("Solving problems like DSA")
               

        with col2:

            if st.button("Both equally", use_container_width=True):
                select_option("Both equally")

            if st.button("no idea", use_container_width=True):
                select_option("no idea")

        st.markdown("<br><br>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1,3,1])

        with col1:
            if st.button("← BACK", use_container_width=True):
                prev_step()

        with col3:
            if st.button("NEXT →", use_container_width=True):

                if st.session_state.selected_option:

                    st.session_state.q6 = st.session_state.selected_option

                    next_step()

                    st.rerun()


    elif st.session_state.step == 7:

        st.markdown("""
        <div class='top-text'>
        QUESTION 07 / 07
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='question-title'>
        What's your biggest struggle right now?
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:

            if st.button("Don't know where to start", use_container_width=True):
                select_option("Don't know where to start")

            if st.button("Feeling overwhelmed", use_container_width=True):
                select_option("SFeeling overwhelmed")
               

        with col2:

            if st.button("No consistency", use_container_width=True):
                select_option("No consistency")

            if st.button("Concepts feel too hard", use_container_width=True):
                select_option("Concepts feel too hard")
            if st.button("Losing motivation", use_container_width=True):
                select_option("Losing motivation")

        st.markdown("<br><br>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1,3,1])

        with col1:
            if st.button("← BACK", use_container_width=True):
                prev_step()

        with col3:
            if st.button("NEXT →", use_container_width=True):

                if st.session_state.selected_option:

                    st.session_state.q7 = st.session_state.selected_option

                    next_step()

                    st.rerun()                 

    elif st.session_state.step == 8:
        st.markdown("""
        <div class='top-text'>QUESTION 08 / 08</div>
        <div class='question-title'>Any extra info for the AI?</div>
        """, unsafe_allow_html=True)
        extra_input = st.text_input("Write anything the AI should know about you")

        st.markdown("<br><br>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1,3,1])

        with col1:
            if st.button("← BACK", use_container_width=True):
                prev_step()

        with col3:
            if st.button("NEXT →", use_container_width=True):
                st.session_state.q8 = extra_input
                st.session_state.step = "pay"
                st.session_state.screen = "pay"  
                st.rerun()

                               


elif st.session_state.screen == "pay":
    if "roadmap" not in st.session_state:
        prompt = f"""
        goal: {st.session_state.q1}
        learned: {st.session_state.q2}
        hours: {st.session_state.q3}
        profession: {st.session_state.q4}
        timeline: {st.session_state.q5}
        preference: {st.session_state.q6}
        struggle: {st.session_state.q7}
        important:{st.session_state.q8}

    Create a beginner-friendly personalized coding roadmap.
    Be DENSE with learning content. Pack each phase with real topics.
    Don't stretch simple things across many weeks.
    Each phase should have 5-8 concrete learning steps minimum.
    Steps should be specific skills, not vague goals.
    IMPORTANT: Return ONLY a valid JSON array. 
    No apostrophes in text, use quotes only.
    No special characters.
    No markdown fences.
    Also include things to do and not to do 
    Return ONLY valid JSON. No markdown. No explanation.
    Make it like you have 100 years of exp. in making roadmaps
    Format:
    [
    {{
        "phase": "Phase name",
        "goal": "What user will achieve",
        "steps": ["specific step 1", "specific step 2", ...],
        "duration": "X weeks",
        "tips": [""]
    }}
    ]

    """

        def ai(prompt):
            response = client.chat.completions.create(
                model='llama-3.3-70b-versatile',
                messages=[{"role":"system","content" : "you are powerforge an expert coding mentor"},
                {"role":"user","content":prompt}
                ]
            )
            result = response.choices[0].message.content
            return result
        st.markdown("<br><br><br><div style='text-align:center;'><h2 style='color:#111827;'>Forging your custom path...</h2><p style='color:#6b7280;'>Our AI is analyzing your goals and building a dense curriculum.</p></div>", unsafe_allow_html=True)
        with st.spinner("Forging your path..."):
            if st.session_state.request_count >= MAX_REQUESTS:
                st.error("Rate limit reached. Please try again later.")
                st.stop()
            answer = ai(prompt)
            try:
                answer = answer.strip().replace("```json","").replace("```","").strip()
                roadmap = json.loads(answer)        
                st.session_state.request_count += 1
                st.session_state.roadmap = roadmap
                st.session_state.screen = "roadmap"
                st.session_state.step = 1
                st.rerun()
                
            except Exception as e:
                st.error("rerun please an error occured")
                st.code(answer)


            st.title("your personal roadmap")
            st.caption(
                "A detailed roadmap generated specifically for your goals."
            )

elif st.session_state.screen == "focus":
    
    st.markdown("""
    <style>
    .stApp {
        background-color: white !important;
        background-image: none !important;
    }
    .stApp * {
        color: black !important;
    }
    .stApp * {
    color: black !important;
    }
    div.stButton > button {
        color: #111 !important;
        background: white !important;
    }
          
    </style>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div style='display:flex;justify-content:space-between;align-items:center;padding:8px 12px;border-bottom:1px solid #e0e0e0;margin-bottom:64px;'>
        <div style='font-size:34px;font-weight:900;color:black;'>⚔️ PathForge/Today's Task</div>
        <div style='display:flex;gap:24px;'>
            <span style='font-size:18px;color:#888;cursor:pointer;'></span>
            <span style='font-size:18px;color:#888;cursor:pointer;'></span>
            <span style='font-size:18px;font-weight:700;background:white;color:white;padding:6px 16px;border-radius:6px;cursor:pointer;'></span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    # st.markdown("<h1 style='font-size:42px;font-weight:700;color:black;position:absolute;top:0px;left:0px'>Today's Task</h1>",unsafe_allow_html=True)
    col0 ,col1 ,col2 = st.columns([1,5,1])
    
    phase = st.session_state.roadmap[st.session_state.current_phase]
    step = phase["steps"][st.session_state.current_step]
    st.markdown("""
        <style>

        [data-testid="column"]:first-child > div {
            height: 80vh;
            overflow-y: auto;

            border: 2px solid #dcdcdc;
            border-radius: 18px;

            padding: 18px;
            background: white;
        }

        </style>
        """, unsafe_allow_html=True)
    with col0:
        st.title("Roadmap")

        st.markdown("""
            <style>

            [data-testid="column"]:first-child > div {
                height: 80vh;
                overflow-y: auto;
                padding-right: 10px;
            }

            </style>
            """, unsafe_allow_html=True)
        
        for i, p in enumerate(st.session_state.roadmap):
            if i < st.session_state.current_phase:
                st.markdown(f"### ✅ {p['phase']}")
                for step in p['steps']:
                    st.markdown(
                        f"<div style='margin-left:15px;color:#666;'>✓ {step}</div>",
                        unsafe_allow_html=True
                    )
            elif i == st.session_state.current_phase:
                st.markdown(f"### 📍 {p['phase']}")
                for j, s in enumerate(p['steps']):
                    if j < st.session_state.current_step:
                        st.markdown(
                            f"<div style='margin-left:15px;color:#888;'>✓ <s>{s}</s></div>",
                            unsafe_allow_html=True)
                    elif j == st.session_state.current_step:
                        st.markdown(
                            f"<div style='margin-left:15px;font-weight:700;'>👉 {s}</div>",
                            unsafe_allow_html=True)
                    else:
                        st.markdown(
                            f"<div style='margin-left:15px;color:#666;'>○ {s}</div>",
                            unsafe_allow_html=True)
            else:
                st.markdown(f"### 🔒 {p['phase']}")

    with col1:
        st.markdown(f"""
        <div style='background:#f8f8f8;border:1.5px solid #e0e0e0;border-radius:16px;padding:32px;box-shadow:0 2px 8px rgba(0,0,0,0.06);'>
            <p style='font-size:13px;color:#888;letter-spacing:3px;'>PHASE</p>
            <p style='font-size:28px;font-weight:900;color:black;'>{phase['phase']}</p>
            <p style='font-size:13px;color:#888;letter-spacing:3px;margin-top:16px;'>GOAL</p>
            <p style='font-size:18px;color:#444;'>{phase['goal']}</p>
            <p style='font-size:13px;color:#888;letter-spacing:3px;margin-top:16px;'>TASK ⚡</p>
            <p style='font-size:24px;font-weight:800;color:black;'>{step}</p>
        </div>
        """, unsafe_allow_html=True)
  
        
    with col2:
        st.markdown("<br><br><br><br><br><br><br><br><br><br>",unsafe_allow_html=True)
        if st.button("✅ Mark Done"):
            steps = len(phase['steps'])
            if st.session_state.current_step + 1 >= steps:
                st.session_state.current_phase += 1
                st.session_state.current_step = 0 
            else:
                st.session_state.current_step += 1
            st.rerun()
    
    
    if st.button("← Back to Roadmap"):
        st.session_state.screen = "roadmap"
        st.rerun()

elif st.session_state.screen == "roadmap":
    if "roadmap" not in st.session_state:
        st.error("No roadmap found. Please start over.")
        if st.button("Go Home"):
            go_home()
    else:

    
        st.markdown("""
        <style>
        .stApp {
            background-color: white !important;
            background-image: none !important;
        }
        .stApp * {
            color: black !important;
        }
        a[download] {
            color: white !important;
        }
        div.stButton > button {
            color: #111 !important;
            background: white !important;
        }
        </style>
        """, unsafe_allow_html=True)

        
        roadmap = st.session_state.roadmap
        
        def generate_html(roadmap):
            html_out = "<h1>Your Personal Roadmap</h1>"
            for i, phase in enumerate(roadmap, start=1):
                html_out += f"<h2>{i}. {html.escape(str(phase.get('phase', '')))}</h2>"
                html_out += f"<p><b>Goal:</b> {html.escape(str(phase.get('goal', '')))}</p>"
                html_out += f"<p><b>Duration:</b> {html.escape(str(phase.get('duration', '')))}</p>"
                html_out += "<p><b>Steps:</b></p><ul>"
                for step in phase.get("steps", []):
                    html_out += f"<li>{html.escape(str(step))}</li>"
                html_out += "</ul>"
                tips = phase.get("tips", [])
                if tips:
                    html_out += "<p><b>Tips:</b></p><ul>"
                    for tip in tips:
                        html_out += f"<li>{html.escape(str(tip))}</li>"
                    html_out += "</ul>"
                html_out += "<hr>"
            return html_out

    
        if roadmap:
            
            top_left, top_right = st.columns([8,2])

            with top_left:

                st.markdown("<h1 style='font-size:52px;font-weight:900;margin-bottom:0;'>Your Personal Roadmap</h1>", unsafe_allow_html=True)

                st.markdown("<p style='color:#555;font-size:16px;margin-top:0;'>A detailed roadmap generated specifically for your goals.</p>", unsafe_allow_html=True)

            with top_right:

                b1, b2 = st.columns([1,1], gap="small")

                with b1:
                    if st.button("🏠 Home", use_container_width=True):
                        go_home()

                with b2:
                    if st.button("⚡ Focus", use_container_width=True):
                        st.session_state.screen = "focus"
                        st.rerun()

                

            with top_left:
                    st.markdown('<div class="roadmap-card">', unsafe_allow_html=True)
                    for i, phase in enumerate(roadmap, start=1):
                        st.markdown(f"""
                        <div style='background:white;border:1.5px solid #e0e0e0;border-radius:16px;padding:28px;margin-bottom:20px;box-shadow:0 2px 8px rgba(0,0,0,0.06);'>
                        <h3 style='color:black;margin-bottom:16px;'>{i}. {phase.get('phase','')}</h3>
                        <p style='color:#444;'><b>🎯 Goal:</b> {phase.get('goal','')}</p>
                        <p style='color:#444;'><b>⏳ Duration:</b> {phase.get('duration','')}</p>
                        <p style='color:black;'><b>📚 Steps:</b></p>
                        {''.join([f"<p style='color:#333;'>✅ {s}</p>" for s in phase.get('steps',[])])}
                        {'<p style="color:black;"><b>💡 Tips:</b></p>' + ''.join([f"<p style=color:#555;>➡️ {t}</p>" for t in phase.get('tips',[])]) if phase.get('tips') else ''}
                        </div>
                        """, unsafe_allow_html=True)


                    html_data = generate_html(roadmap)
                    b64 = base64.b64encode(html_data.encode()).decode()
                    href = f'<a href="data:text/html;base64,{b64}" download="my_roadmap.html" style="display:inline-block;padding:12px 24px;background:black;color:white !important;border-radius:8px;text-decoration:none;font-weight:700;">⬇ Download Roadmap</a>'
                    st.markdown(href, unsafe_allow_html=True)


    






