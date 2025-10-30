import streamlit as st

st.set_page_config(
    page_title="Sherielyn Guadiana | Portfolio",
    page_icon="🌙",
    layout="wide",
)

# ---- CSS ----
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
    background-color: #0E1117;
    color: #EAEAEA;
}

/* HEADERS */
h1, h2, h3 {
    font-weight: 600;
    color: #00CEC9;
}

/* SECTION DIVIDERS */
.section {
    padding: 0.5rem 2rem;
    margin: 2rem 0;
    border-radius: 12px;
    background-color: #1B1F26;
    box-shadow: 0 4px 12px rgba(0,0,0,0.4);
}

/* BUTTONS */
div.resume-btn button {
    background-color: #7B5BF5;
    color: white;
    border: none;
    padding: 10px 20px;
    border-radius: 8px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0px 4px 10px rgba(0, 0, 0, 0.3);
    outline: none;
}

/* Hover effect */
div.resume-btn button:hover {
    background-color: #5A3FE0;
    color: #FFF;
    box-shadow: 0px 6px 14px rgba(0, 0, 0, 0.4);
}

div.stButton > button {
    background-color: #7B5BF5 !important;
        color: white !important;
        border: none !important;
        padding: 10px 20px !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        cursor: pointer !important;
        box-shadow: 0px 4px 10px rgba(0, 0, 0, 0.2);
        outline: none !important;
        transition: all 0.3s ease !important;
}

div.stButton > button:hover {
    background-color: #81ECEC;
    color: #000;
}

/* PROGRESS BAR */
[data-testid="stProgress"] > div > div > div > div {
    background-color: #7B5BF5;
}

/* LINKS */
a {
    color: #74b9ff;
    text-decoration: none;
}
a:hover {
    text-decoration: underline;
}

/* IMAGES */
img {
    border-radius: 12px;
}

/* METRICS */
[data-testid="stMetricValue"] {
    color: #00CEC9 !important;
    font-weight: 600;
    font-size: 1.2rem;
}
</style>
""", unsafe_allow_html=True)


# ---- HOME SECTION ----
st.markdown('<div class="section">', unsafe_allow_html=True)
col1, col2 = st.columns([1, 2])
with col1:
    st.image("./assets/profile.jpg", width=350)
with col2:
    st.title("🌙 Sherielyn Guadiana")
    st.subheader("Computer Science Student | Aspiring Software Engineer | Designer at Heart")
    st.markdown("""
    Hi! I'm **Sherielyn C. Guadiana**, a passionate Computer Science student who loves turning ideas into digital experiences.  
    I enjoy designing, coding, and solving real-world problems through creative, user-friendly software.  

    > “Success is not final, failure is not fatal: it is the courage to continue that counts.” – Winston Churchill
    """)

    st.markdown("""
    <div class="resume-btn">
        <a href="https://drive.google.com/file/d/1VcQ06lBDwlMcTsgWwxQvL0s2XNw7opTV/view?usp=sharing" target="_blank">
            <button>📄 View Resume</button>
        </a>
    </div>
    """, unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)


# ---- AUTOBIOGRAPHY ----

st.markdown('<div class="section">', unsafe_allow_html=True)
st.header("🪶Autobiography")
col1, col2, col3 = st.columns([1, 1, 1])

divider_style = """
<div style='border-left: 1px solid rgba(255,255,255,0.1); height: 100%; margin: auto 20px;'></div>
"""

with col1:
    st.markdown(
        "<div style='margin-top: 20px; margin-bottom: 15px; font-size:20px; font-weight:600; color:#B0B0B0;'>Family Background</div>",
        unsafe_allow_html=True
    )
    st.markdown("""
    My name is **Sherielyn C. Guadiana**, and I currently reside in *Barangay Hipodromo, Cebu City, Philippines*. 
    I was born on **May 25, 2005**, in Cebu City, and I am now **20 years old**. I am the youngest of three daughters in our family, 
    which has given me a special role as the bringer of joy and laughter at home.

    My father, **Oscar D. Guadiana Jr.**, is a hardworking PUJ operator and driver whose dedication and discipline inspire me every day. 
    My mother, **Marivic C. Guadiana**, is a loving and nurturing housewife — the heart of our home who supports all of us with patience, 
    guidance, and care.

    Being the youngest, I’ve always had a playful and lively bond with my family. I enjoy joking around with my parents and sisters, 
    bringing laughter and light to our household. My eldest sister, **Shena Mae**, a licensed Psychology graduate, is our family’s 
    wise counselor, while my other sister, **Shello Jane**, a BS Education major in Mathematics graduate, is known for her kindness 
    and for being the “cook of the house.” Each of them adds warmth, wisdom, and stability to our family, while I add the energy 
    and humor that keep our home alive.
    """)

with col2:
    st.markdown(divider_style, unsafe_allow_html=True)
    st.markdown("<span style='font-size:20px; font-weight:600; color:#B0B0B0;'>Education Journey</span>", unsafe_allow_html=True)
    st.markdown("""
    My educational journey began at **Hipodromo Elementary School**, where I studied from day-care up to grade 6. 
    Even at a young age, I was an active learner who participated in quiz bees, journalism, folk dances, declamation speeches 
    (placing 2nd once), investigatory projects, and scrabble competitions up to the district level.

    For **Junior High School**, I attended **Abellana National School**, where I became more focused on academics and 
    earned my first *High Honor* recognition in Grade 8. During **Senior High School** at the **University of Cebu**, 
    I took on leadership roles in every research project, both qualitative and quantitative. In Grade 12, my three-member 
    research team won the **Best Paper Award** and helped UC achieve **7th place** in the **National Biology Olympics**, 
    a national research competition. These experiences honed my critical thinking, teamwork, and leadership skills, 
    all of which prepared me for the next chapter of my journey.
    """)

with col3:
    st.markdown(divider_style, unsafe_allow_html=True)
    st.markdown("<span style='font-size:20px; font-weight:600; color:#B0B0B0;'>College Life</span>", unsafe_allow_html=True)
    st.markdown("""
    After finishing **Senior High School**, I took a leap into a completely different world by enrolling in **BS Computer Science**
    at **Cebu Institute of Technology–University (CIT-U)**. Initially, this wasn’t my dream path — I always wanted to become a **nurse**, 
    driven by my passion for helping others. However, due to financial limitations, my parents encouraged me to consider Computer Science 
    as a more practical alternative.

    At first, the shift was incredibly difficult. With little background in computers or programming, every coding task felt like learning 
    a new language — one filled with endless logic and syntax errors. My early grades reflected the struggle, and there were moments I 
    questioned my place in this course.

    Yet, I refused to give up. I learned to see programming as more than just typing code — it became a creative outlet. Each success, whether 
    fixing an error or building a working program, gave me a sense of accomplishment. Over time, I realized that Computer Science, like nursing, 
    also requires **patience, empathy, and problem-solving**.

    Through late-night study sessions and endless curiosity, I began to find joy in what once felt foreign. Now, as a **third-year student**, 
    I look back proudly at how far I’ve come. I’ve grown not only in skill but in resilience, embracing a path that taught me the value of 
    perseverance and the beauty of unexpected opportunities.
    """)

st.markdown('</div>', unsafe_allow_html=True)


# ---- SKILLS ----
st.markdown('<div class="section">', unsafe_allow_html=True)
st.header("⚙️Skills")

col1, col2, col3 = st.columns(3)
with col1:
    st.subheader("Technical Skills")
    st.write("**Python**")
    st.progress(0.7)
    st.write("**C, C#**")
    st.progress(0.7)
    st.write("**C++**")
    st.progress(0.9)
    st.write("**Java**")
    st.progress(0.8)
with col2:
    st.markdown("<div style='margin-top:62px;'>", unsafe_allow_html=True)
    st.write("**Kotlin**")
    st.progress(0.8)
    st.write("**HTML, CSS, Tailwind, JavaScript, React, TypeScript**")
    st.progress(0.9)
    st.write("**Github, Figma**")
    st.progress(0.75)
    st.write("**SQL & Databases**")
    st.progress(0.7)
with col3:
    st.subheader("Soft Skills")
    st.write("🗣️ **Communication**")
    st.progress(0.8)
    st.write("🤝 **Teamwork**")
    st.progress(0.9)
    st.write("🎯 **Problem Solving**")
    st.progress(0.8)
    st.write("📚 **Leadership**")
    st.progress(0.9)
st.markdown('</div>', unsafe_allow_html=True)


# ---- PROJECTS ----
st.markdown('<div class="section">', unsafe_allow_html=True)
st.header("💼 Projects")
st.markdown("Here are a few projects I’ve built that combine creativity and logic.")

col1, col2 = st.columns(2)
with col1:
    st.markdown("""
        **🍳Cooking Ina: Ang Sarap!**  
        A Filipino cooking game where you serve dishes before time runs out.<br> 
        *Tech:* JavaFX, Canva, MySQL  
        <a href="https://github.com/ero-s/Cooking-Ina-Ang-Sarap-.git" target="_blank">
        🔗 View on GitHub
        </a>
        """, unsafe_allow_html=True)
    st.image("./assets/Cooking_Ina.png", use_container_width=True)

    st.markdown("""
            <br>**❌⭕Ultimate Tic-Tac-Toe**  
            Ultimate Tic Tac Toe is a strategic 9×9 twist on the classic game.<br> 
            *Tech:* Android Studio, Kotlin, Canva   
            <a href="https://github.com/SherieHub/Ultimate_TicTacToe_Mobile_Game.git" target="_blank">
            🔗 View on GitHub
            </a>
            """, unsafe_allow_html=True)
    st.image("./assets/Ultimate_TicTacToe.png", use_container_width=True)

with col2:
    st.markdown("""
    **🏠Prime Properties**  
    A real estate management platform for agents, buyers, and sellers.  
    *Tech:* PHP, MySQL, JavaScript, HTML, CSS  
    <a href="https://github.com/SherieHub/Prime-Properties.git" target="_blank">
        🔗 View on GitHub
        </a>
        """, unsafe_allow_html=True)
    st.image("./assets/Prime_Properties.png", use_container_width=True)

    st.markdown("""
        <br>**🌱Harvest Fest: A Brotherly Tale**  
        An RPG following two brothers on their farm as they fight monsters and uncover their story.  
        *Tech:* Java, Piskel, Canva  
        <a href="https://github.com/ero-s/HarvestFest.git" target="_blank">
            🔗 View on GitHub
            </a>
            """, unsafe_allow_html=True)
    st.image("./assets/Harvest_Fest.png", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)


# ---- ACHIEVEMENTS ----
st.markdown('<div class="section">', unsafe_allow_html=True)
st.header("📊 Achievements & Learning")

st.markdown("""
I’m proud of my progress and how I continuously push myself to grow as a developer and designer.
""")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Projects Completed", 4)
with col2:
    st.metric("Coding Hours", "3+ Hours/Day")
with col3:
    st.metric("Certificates Earned", 3)

grades_data = {
    "Semester": ["1st Year - 1st Sem", "1st Year - 2nd Sem", "2nd Year - 1st Sem", "2nd Year - 2nd Sem"],
    "Final Grade": [4.71, 4.57, 4.76, 4.43]
}

st.line_chart(data=grades_data, x="Semester", y="Final Grade", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)


# ---- CONTACT ----
st.markdown('<div class="section">', unsafe_allow_html=True)
st.header("💬 Contact Me")
st.markdown("""
Let’s collaborate, share ideas, or just connect!  
Feel free to reach out anytime — I’d love to hear from you.
""")

st.markdown("""
📱 **Phone Number:** 09533923688  
📧 **Email:** sherielyn.guadiana@cit.edu   
💻 [GitHub](https://github.com/SherieHub)
""")
st.markdown('</div>', unsafe_allow_html=True)
