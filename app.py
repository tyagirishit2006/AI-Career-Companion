import streamlit as st, sqlite3, re
from pathlib import Path
from datetime import datetime
try:
    from pypdf import PdfReader
except Exception:
    PdfReader = None

st.set_page_config(page_title="Career Companion", page_icon="🚀", layout="wide")
DB = Path(__file__).with_name("career_companion.db")

def db_init():
    with sqlite3.connect(DB) as c:
        c.execute("CREATE TABLE IF NOT EXISTS activity(id INTEGER PRIMARY KEY, time TEXT, action TEXT, detail TEXT)")
def log(action, detail=""):
    with sqlite3.connect(DB) as c:
        c.execute("INSERT INTO activity(time,action,detail) VALUES(?,?,?)",(datetime.now().strftime("%d %b %Y, %I:%M %p"),action,detail))
def history(n=100):
    with sqlite3.connect(DB) as c:
        return c.execute("SELECT time,action,detail FROM activity ORDER BY id DESC LIMIT ?",(n,)).fetchall()
db_init()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root{--ink:#172033;--muted:#64748b;--purple:#5145cd;--line:#e5eaf3}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:#f5f7fc;color:var(--ink)}
[data-testid="stMainBlockContainer"]{max-width:1280px;padding-top:2rem;padding-bottom:3rem}
h1,h2,h3,h4{font-family:'Manrope',sans-serif!important;color:#172033!important}
p,label,li{color:#172033}
[data-testid="stCaptionContainer"] p{color:#64748b!important}
[data-testid="stSidebar"]{background:#111827;border-right:1px solid #273449}
[data-testid="stSidebar"] *{color:#f8fafc!important}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{color:#cbd5e1!important}
[data-testid="stSidebar"] hr{border-color:#334155}
.hero{background:linear-gradient(120deg,#172b4d,#3730a3 58%,#635bdb);border-radius:22px;padding:30px 34px;color:white;margin-bottom:22px;box-shadow:0 14px 35px #3730a31c}
.hero h1{color:white!important;font-size:2.25rem!important;margin:0 0 8px}
.hero p{color:#e0e7ff!important;margin:0}
.eyebrow{color:#c7d2fe;font-size:.72rem;font-weight:700;letter-spacing:1.5px;margin-bottom:10px}
.feature{background:white;border:1px solid var(--line);border-radius:17px;padding:20px;min-height:165px;box-shadow:0 4px 16px #0f172a09}
.feature h3{font-size:1.05rem!important;margin:8px 0}
.feature p{color:#64748b!important;font-size:.9rem}
div[data-testid="stMetric"]{background:white;border:1px solid var(--line);border-radius:16px;padding:16px 18px}
[data-testid="stMetricLabel"],[data-testid="stMetricLabel"] p{color:#64748b!important}
[data-testid="stMetricValue"]{color:#172033!important;font-family:'Manrope',sans-serif}
.stButton>button,.stDownloadButton>button{background:#5145cd;color:white!important;border:0;border-radius:10px;font-weight:700;min-height:2.6rem}
.stButton>button:hover,.stDownloadButton>button:hover{background:#4035ad;color:white!important}
input,textarea,[data-baseweb="select"]>div{background:white!important;color:#172033!important;border-color:#cbd5e1!important;border-radius:10px!important}
input::placeholder,textarea::placeholder{color:#94a3b8!important}
[data-testid="stAlert"]{border-radius:12px}
[data-testid="stAlert"] p,[data-testid="stAlert"] span{color:#172033!important}
[data-testid="stExpander"]{background:white;border:1px solid var(--line);border-radius:12px}
[data-testid="stExpander"] summary,[data-testid="stExpander"] summary p{color:#172033!important}
[data-testid="stFileUploader"]{background:white;border:1px dashed #a5b4fc;border-radius:13px;padding:12px}
[data-testid="stFileUploader"] *{color:#172033!important}
.stProgress>div>div>div{background:#5145cd}
hr{border-color:#e2e8f0}
.pill{display:inline-block;padding:5px 10px;border-radius:99px;background:#eef2ff;color:#4338ca;font-size:.75rem;font-weight:700}
</style>
""",unsafe_allow_html=True)

ROLES={
"Machine Learning Engineer":["Python","Machine Learning","Statistics","NumPy","Pandas","Scikit-learn","Deep Learning","SQL","Git","Model Evaluation"],
"AI Engineer":["Python","Machine Learning","Deep Learning","LLMs","Prompt Engineering","APIs","Vector Databases","Git","SQL","Model Deployment"],
"Data Scientist":["Python","Statistics","SQL","Pandas","NumPy","Data Visualization","Machine Learning","Scikit-learn"],
"Python Developer":["Python","OOP","Data Structures","APIs","Flask","FastAPI","SQL","Git","Testing"],
"Data Analyst":["SQL","Excel","Python","Pandas","Data Cleaning","Statistics","Power BI","Data Visualization"],
"Software Engineer":["Data Structures","Algorithms","Python","Java","OOP","SQL","Git","Testing","APIs"],
"Web Developer":["HTML","CSS","JavaScript","React","APIs","Git","Responsive Design","SQL"],
"Cloud Engineer":["Linux","Networking","Python","AWS","Docker","CI/CD","Git","Security"],
"Cybersecurity Analyst":["Networking","Linux","Security Fundamentals","Python","SIEM","Incident Response","Risk Assessment"]
}
PROJECTS={
"Machine Learning Engineer":["Build a classification model and evaluation report","Create an end-to-end ML pipeline","Deploy a model behind a simple API"],
"AI Engineer":["Build a document Q&A prototype","Create an AI assistant workflow","Deploy an inference API"],
"Data Scientist":["Explore a public dataset","Build and explain a predictive model","Create an interactive dashboard"],
"Python Developer":["Build a REST API","Create a database-backed app","Add tests and documentation"],
"Data Analyst":["Analyze a real-world dataset","Build a KPI dashboard","Present findings in a report"],
"Software Engineer":["Build a full-stack application","Design a REST API","Practice data structures and algorithms"],
"Web Developer":["Build a responsive portfolio","Create a React app using an API","Build a CRUD application"],
"Cloud Engineer":["Deploy a web app","Containerize an app with Docker","Create a CI/CD pipeline"],
"Cybersecurity Analyst":["Analyze sample security logs","Document a home-lab assessment","Write a security checklist"]
}
def header(title,sub,emoji):
    st.markdown(f'<div class="hero"><div class="eyebrow">CAREER COMPANION WORKSPACE</div><h1>{emoji} {title}</h1><p>{sub}</p></div>',unsafe_allow_html=True)
def skills(s):
    return {x.strip().lower() for x in re.split(r"[,;\n]",s) if x.strip()}
def read_resume(f):
    if f.name.lower().endswith(".txt"): return f.getvalue().decode("utf-8",errors="ignore")
    if PdfReader is None: raise RuntimeError("PDF reader unavailable; install requirements.txt.")
    return "\n".join(p.extract_text() or "" for p in PdfReader(f).pages)

PAGES=["Dashboard","Resume Analyzer","Skill Gap Analyzer","Learning Roadmap","Mock Interview","Cover Letter Generator","Career Assistant","Activity History"]
if "page" not in st.session_state: st.session_state.page="Dashboard"
if "resume" not in st.session_state: st.session_state.resume=""
with st.sidebar:
    st.markdown("## 🚀 Career Companion")
    st.markdown("<p style='color:#cbd5e1!important'>A smarter workspace for your next career move.</p>",unsafe_allow_html=True)
    st.divider()
    st.caption("WORKSPACE")
    st.radio("Navigate",PAGES,key="page",label_visibility="collapsed")
    st.divider()
    st.markdown("<span class='pill'>LOCAL MODE</span>",unsafe_allow_html=True)
    st.caption("No API key required. Data stays in this project folder.")

page=st.session_state.page
if page=="Dashboard":
    header("Build a career you're confident in.","Analyze your profile, discover skill gaps and prepare for your next opportunity.","🚀")
    acts=history()
    a,b,c=st.columns(3)
    a.metric("Career tools","6","Ready to explore")
    b.metric("AI / API setup","Not required","Local mode")
    c.metric("Activities saved",len(acts),"Stored locally")
    st.markdown("### Your career workspace")
    st.caption("Choose a tool to start. Your activity is saved automatically.")
    cards=[("📄","Resume Analyzer","Review resume structure, identify strengths and get improvements."),
           ("🎯","Skill Gap Analyzer","Compare your current skills with a target role."),
           ("🗺️","Learning Roadmap","Turn missing skills into a practical learning plan."),
           ("🎤","Mock Interview","Practice role-specific questions and review your answers."),
           ("✉️","Cover Letter Generator","Draft a job-specific cover letter you can personalize."),
           ("💬","Career Assistant","Get guidance on projects, skills and career planning.")]
    cols=st.columns(3)
    for i,(ico,title,desc) in enumerate(cards):
        with cols[i%3]:
            st.markdown(f'<div class="feature"><div style="font-size:28px">{ico}</div><h3>{title}</h3><p>{desc}</p></div>',unsafe_allow_html=True)
            if st.button("Open "+title,key=f"open{i}",use_container_width=True):
                st.session_state.page=title; st.rerun()
    st.info("Recommended path: Resume Analyzer → Skill Gap Analyzer → Learning Roadmap → Mock Interview.")
    if acts:
        st.markdown("### Recent activity")
        for t,a,d in acts[:3]: st.markdown(f"**{a}** · {t}  \n{d}")
elif page=="Resume Analyzer":
    header("Resume Analyzer","Get a structured review and practical ways to improve your resume.","📄")
    st.info("Transparent local checklist only. This is not an employer ATS score.")
    f=st.file_uploader("Upload resume (PDF or TXT)",type=["pdf","txt"])
    if f:
        try:
            st.session_state.resume=read_resume(f)
            st.success(f"Loaded {len(st.session_state.resume.split())} words.")
        except Exception as e: st.error(str(e))
    txt=st.text_area("Or paste resume text",value=st.session_state.resume,height=220)
    st.session_state.resume=txt
    if st.button("Analyze my resume",type="primary",disabled=not bool(txt.strip())):
        lo=txt.lower()
        checks={"Contact details":any(x in lo for x in ["@","linkedin","github","phone"]),
        "Summary / Objective":any(x in lo for x in ["summary","objective","profile"]),
        "Education":"education" in lo,"Skills":"skills" in lo,"Projects":"project" in lo,
        "Experience":any(x in lo for x in ["experience","internship","employment"]),
        "Certifications":any(x in lo for x in ["certification","certificate","course"]),
        "Achievements":any(x in lo for x in ["achievement","award","activities"])}
        wc=len(txt.split()); nums=len(re.findall(r"\b\d+%?",lo))
        verbs=sum(lo.count(v) for v in ["built","developed","created","implemented","designed","improved","analyzed","deployed"])
        score=min(100,sum(checks.values())*8+(10 if wc>=180 else 5 if wc>=90 else 0)+min(10,nums*2)+min(8,verbs*2))
        st.session_state.resume_result=(score,checks,wc,nums,verbs)
        log("Resume analysis",f"Checklist score {score}/100")
    if "resume_result" in st.session_state:
        score,checks,wc,nums,verbs=st.session_state.resume_result
        x,y=st.columns([1,2])
        with x: st.metric("Readiness checklist",f"{score}/100"); st.progress(score/100); st.caption(f"{wc} words reviewed")
        with y:
            st.markdown("#### Section checklist")
            for k,v in checks.items(): st.write(("✅ " if v else "○ ")+k)
        st.markdown("#### Strengths")
        for k,v in checks.items():
            if v: st.success(f"{k} section detected.")
        st.markdown("#### Areas to improve")
        missing=[k for k,v in checks.items() if not v]
        for k in missing: st.warning(f"Consider adding a clear {k.lower()} section.")
        if wc<180: st.warning("Add concise detail to project and experience bullets.")
        if nums<2: st.warning("Quantify outcomes where truthful: users, records, accuracy or time saved.")
        if verbs<3: st.warning("Start bullets with action verbs such as built, developed, tested or deployed.")
elif page=="Skill Gap Analyzer":
    header("Skill Gap Analyzer","Compare your current skills with a selected career role.","🎯")
    role=st.selectbox("Target role",list(ROLES))
    current=st.text_area("Current skills (comma-separated)",placeholder="Python, SQL, Pandas, Git")
    if st.button("Analyze skill gap",type="primary"):
        have=skills(current); required=ROLES[role]
        matched=[s for s in required if s.lower() in have]; missing=[s for s in required if s.lower() not in have]
        st.session_state.gap=(role,matched,missing,round(len(matched)/len(required)*100))
        log("Skill gap analysis",f"{role}: {round(len(matched)/len(required)*100)}%")
    if "gap" in st.session_state:
        r,m,miss,p=st.session_state.gap
        st.markdown(f"### Your match for {r}"); st.metric("Skill match",f"{p}%"); st.progress(p/100)
        l,rcol=st.columns(2)
        with l:
            st.markdown("#### Skills matched")
            for s in m: st.success(s)
            if not m: st.write("No direct keyword matches yet.")
        with rcol:
            st.markdown("#### Skills to develop")
            for s in miss: st.warning(s)
        st.caption("Keyword comparison only; it does not assess proficiency or equivalent terms.")
elif page=="Learning Roadmap":
    header("Learning Roadmap","Turn a target role into a phased learning plan.","🗺️")
    role=st.selectbox("Target role",list(ROLES)); level=st.selectbox("Current level",["Beginner","Intermediate","Advanced"])
    weeks=st.select_slider("Time available",options=[4,6,8,10,12],value=8,format_func=lambda x:f"{x} weeks")
    if st.button("Generate roadmap",type="primary"):
        st.session_state.roadmap=(role,level,weeks); log("Roadmap created",f"{role}, {weeks} weeks")
    if "roadmap" in st.session_state:
        role,level,weeks=st.session_state.roadmap
        st.markdown(f"### {weeks}-week roadmap for {role}")
        phases=[ROLES[role][i::4] for i in range(4)]
        names=["Foundations","Core skills","Applied practice","Portfolio & preparation"]
        for i,items in enumerate(phases):
            with st.expander(f"Phase {i+1}: {names[i]}",expanded=i==0):
                for s in items: st.checkbox(s,key=f"road_{role}_{weeks}_{i}_{s}")
        st.markdown("### Suggested portfolio projects")
        for p in PROJECTS[role]: st.write("• "+p)
elif page=="Mock Interview":
    header("Mock Interview","Practice common questions and review the structure of your answers.","🎤")
    role=st.selectbox("Interview role",list(ROLES)); kind=st.radio("Question type",["General","Technical","Behavioral"],horizontal=True)
    qs={"General":["Tell me about yourself and a project you are proud of.","Why are you interested in this role?","How do you learn a new technology?"],
    "Technical":["Explain a technical concept from your target role.","Walk me through a project you built and your design choices.","How would you debug an unexpected program result?"],
    "Behavioral":["Describe a challenge you solved with a team.","Tell me about a mistake and what you learned.","How do you prioritize competing deadlines?"]}
    qkey=f"q_{role}_{kind}"
    if qkey not in st.session_state: st.session_state[qkey]=0
    st.markdown(f'<div class="feature"><span class="pill">{kind} · {role}</span><h3 style="margin-top:14px">{qs[kind][st.session_state[qkey]]}</h3></div>',unsafe_allow_html=True)
    if st.button("Next question"): st.session_state[qkey]=(st.session_state[qkey]+1)%len(qs[kind]); st.rerun()
    ans=st.text_area("Your answer",height=180,placeholder="For experience questions, try Situation, Task, Action and Result.")
    if st.button("Review answer",type="primary",disabled=not bool(ans.strip())):
        feedback=[]
        if len(ans.split())<35: feedback.append("Add context, your specific actions and the outcome.")
        else: feedback.append("Good detail level. Ensure every paragraph answers the question directly.")
        if any(x in ans.lower() for x in ["i built","i developed","i implemented","i led"]): feedback.append("You make your own contribution clear.")
        else: feedback.append("Use first-person examples to show your individual contribution.")
        if any(x in ans.lower() for x in ["result","improved","reduced","increased","learned","%"]): feedback.append("You mention an outcome or lesson; make it specific if possible.")
        else: feedback.append("Add a concrete result, measurable outcome or lesson.")
        st.session_state.interview_feedback=feedback; log("Interview answer reviewed",role)
    if "interview_feedback" in st.session_state:
        st.markdown("### Feedback")
        for f in st.session_state.interview_feedback: st.info(f)
        st.caption("Writing-structure feedback only; technical correctness is not evaluated.")
elif page=="Cover Letter Generator":
    header("Cover Letter Generator","Create an editable first draft for a specific opportunity.","✉️")
    a,b=st.columns(2)
    with a:
        name=st.text_input("Your name"); role=st.text_input("Job title"); company=st.text_input("Company")
    with b:
        sk=st.text_input("Relevant skills",placeholder="Python, SQL, Pandas")
        project=st.text_input("Relevant project or experience")
        tone=st.selectbox("Tone",["Professional","Confident","Enthusiastic"])
    if st.button("Generate cover letter",type="primary",disabled=not all([name.strip(),role.strip(),company.strip()])):
        st.session_state.letter=f"""Dear Hiring Team,

I am writing to express my interest in the {role} opportunity at {company}. I am keen to contribute my technical foundation, curiosity and willingness to learn to your team.

My relevant skills include {sk or 'programming, problem-solving and collaborative development'}. Through {project or 'academic and personal projects'}, I have been developing my ability to approach problems methodically, build practical solutions and communicate my work.

I would welcome the opportunity to learn from your team and contribute to meaningful projects. Thank you for considering my application.

Sincerely,
{name}"""
        log("Cover letter drafted",f"{role} at {company}")
    if "letter" in st.session_state:
        letter=st.text_area("Edit your cover letter",value=st.session_state.letter,height=300,key="letter_edit")
        st.download_button("Download cover letter",letter,file_name="cover_letter.txt")
elif page=="Career Assistant":
    header("Career Assistant","Practical offline guidance for learning, projects and job preparation.","💬")
    answers={
    "How should I start learning machine learning?":"Start with Python, NumPy and Pandas. Learn descriptive statistics, then supervised learning: regression, classification and model evaluation. Build small projects and document your decisions.",
    "What should a student portfolio include?":"Include 2–4 finished projects with clear READMEs, setup instructions, screenshots, technologies and your personal contribution. Show both fundamentals and a practical problem-solving project.",
    "How can I prepare for internships?":"Prepare a concise resume, a small project portfolio, programming fundamentals, data structures, SQL basics and clear explanations of your own work. Practice introducing yourself and describing projects.",
    "How do I improve my resume?":"Tailor it to each role. Use clear headings, concise action-led bullets, relevant skills and measurable outcomes where truthful. Put relevant projects near the top and proofread carefully.",
    "How do I explain a project in an interview?":"Explain the problem, your role, architecture, technologies, a challenge, testing, outcome and what you would improve. Be honest about what you personally implemented."}
    st.info("Offline guidance library; this is not a connected generative-AI chatbot.")
    choice=st.selectbox("Choose a question",list(answers))
    if st.button("Get guidance",type="primary"):
        st.session_state.guidance=answers[choice]; log("Career guidance viewed",choice)
    custom=st.text_input("Or ask your own question")
    if st.button("Get general guidance"):
        q=custom.lower()
        if any(x in q for x in ["resume","cv","ats"]): result=answers["How do I improve my resume?"]
        elif any(x in q for x in ["interview","internship","job"]): result=answers["How can I prepare for internships?"]
        elif any(x in q for x in ["project","portfolio","github"]): result=answers["What should a student portfolio include?"]
        elif any(x in q for x in ["machine learning"," ai"," ml"]): result=answers["How should I start learning machine learning?"]
        else: result="Define the goal, break it into a small next step, identify the skills and resources required, build something practical and review progress weekly. Add your target role and current level for more focused guidance."
        st.session_state.guidance=result; log("Career guidance requested",custom[:100])
    if "guidance" in st.session_state: st.markdown(f'<div class="feature"><p>{st.session_state.guidance}</p></div>',unsafe_allow_html=True)
elif page=="Activity History":
    header("Activity History","Review the career tasks recorded on this device.","🕘")
    acts=history(250)
    if not acts: st.info("No activity yet. Start using the career tools.")
    for t,a,d in acts:
        with st.container(border=True):
            st.markdown(f"**{a}**"); st.caption(t)
            if d: st.write(d)
    if acts and st.button("Clear activity history"):
        with sqlite3.connect(DB) as c: c.execute("DELETE FROM activity")
        st.rerun()

st.markdown("<div style='text-align:center;color:#94a3b8;font-size:.78rem;padding:28px 0 4px'>CAREER COMPANION · LOCAL CAREER DEVELOPMENT WORKSPACE</div>",unsafe_allow_html=True)
