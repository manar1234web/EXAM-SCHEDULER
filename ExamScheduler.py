import streamlit as st
import pandas as pd

# ================== EXAM SCHEDULER ==================
class ExamScheduler:

    def __init__(self, courses, students, rooms, timeslots):
        self.courses = courses
        self.students = students
        self.rooms = rooms
        self.timeslots = timeslots
        self.schedule = {}

    def get_conflict_matrix(self):
        conflicts = {c: set() for c in self.courses}
        for c1 in self.courses:
            for c2 in self.courses:
                if c1 != c2:
                    shared = set(self.students[c1]) & set(self.students[c2])
                    if shared:
                        conflicts[c1].add(c2)
        return conflicts

    def is_valid(self, course, timeslot, room):
        current_day = timeslot.split(" ")[0]
        for scheduled_course, (t, r) in self.schedule.items():
            scheduled_day = t.split(" ")[0]
            shared = set(self.students[course]) & set(self.students[scheduled_course])
            if shared and scheduled_day == current_day:
                return False
            if t == timeslot and r == room:
                return False
        return True

    def score(self, course, timeslot, room):
        penalty = 0
        if self.rooms[room] < len(self.students[course]):
            penalty += 50
        return penalty

    def mrv(self, unassigned):
        def options(course):
            return sum(
                1 for t in self.timeslots for r in self.rooms
                if self.is_valid(course, t, r)
            )
        return min(unassigned, key=options)

    def backtrack(self, unassigned):
        if not unassigned:
            return True
        course = self.mrv(unassigned)
        unassigned.remove(course)
        best_option = None
        best_score = float("inf")
        for t in self.timeslots:
            for r in self.rooms:
                if self.is_valid(course, t, r):
                    s = self.score(course, t, r)
                    if s < best_score:
                        best_score = s
                        best_option = (t, r)
        if best_option:
            self.schedule[course] = best_option
            result = self.backtrack(unassigned)
            if result:
                return True
            del self.schedule[course]
        unassigned.insert(0, course)
        return False

    def expand_timeslots(self):
        days = ["Sun", "Mon", "Tue", "Wed", "Thu"]
        times = ["9-11", "11-1", "1-3", "3-5"]
        extra = []
        for d in days:
            for tm in times:
                slot = f"{d} {tm}"
                if slot not in self.timeslots:
                    extra.append(slot)
        return extra

    def solve(self):
        unassigned = list(self.courses)
        if self.backtrack(unassigned):
            return self.schedule
        self.schedule = {}
        extra = self.expand_timeslots()
        for slot in extra:
            self.timeslots.append(slot)
            unassigned = list(self.courses)
            if self.backtrack(unassigned):
                return self.schedule
            self.schedule = {}
        return self.schedule


# ================== PAGE ==================
st.set_page_config(
    page_title="Exam Scheduler",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ================== STATE ==================
if "theme" not in st.session_state:
    st.session_state.theme = "light"
if "lang" not in st.session_state:
    st.session_state.lang = "ar"
if "schedule_result" not in st.session_state:
    st.session_state.schedule_result = None


# ================== TRANSLATION ==================
def t(ar, en):
    return ar if st.session_state.lang == "ar" else en


# ================== STUDENTS DB ==================
if "students_db" not in st.session_state:
    st.session_state.students_db = {
        "المستوى 1": ["Alya", "Sara", "Noura", "Layan", "Maha"],
        "المستوى 2": ["Sara", "Reem", "Layan", "Huda", "Dana"],
        "المستوى 3": ["Noura", "Maha", "Raghad", "Saja", "Abeer"],
        "المستوى 4": ["Alya", "Reem", "Huda", "Dana", "Saja"],
        "المستوى 5": ["Maha", "Layan", "Sara", "Abeer", "Noura"],
    }

# ================== ROOMS DB ==================
if "rooms_db" not in st.session_state:
    st.session_state.rooms_db = {
        "Hall A": 50,
        "Hall B": 40,
        "Hall C": 35,
        "Hall D": 60,
        "Hall E": 45,
        "Hall F": 30,
        "Hall G": 55,
        "Hall H": 25,
    }

# ================== COURSES INIT ==================
if "courses" not in st.session_state:
    st.session_state.courses = [
        {
            "name": "CS101",
            "level": "المستوى 1",
            "students": [],
            "room": "Hall A",
            "day": "Sun",
            "time": "9-10",
        },
        {
            "name": "CS102",
            "level": "المستوى 2",
            "students": [],
            "room": "Hall B",
            "day": "Mon",
            "time": "11-12",
        },
    ]

# ================== 1. COLORS & THEME LOGIC ==================
direction = "rtl" if st.session_state.get("lang", "ar") == "ar" else "ltr"
text_align = "right" if st.session_state.get("lang", "ar") == "ar" else "left"

if st.session_state.theme == "light":
    color_scheme = "light"
    bg = "#EAF4FE"
    card = "#FFFFFF"
    inner_card = "#FFFFFF"
    text = "#0F1620"
    muted_text = "#909291"
    border = "#E2E8F0"
    pill_bg = "#FFFFFF"
    pill_border = "#DCE6F1"
    pill_hover = "#F4F8FD"
    accent = "#02A3DF"
    accent_hover = "#0284C7"
    input_bg = "#FFFFFF"
    placeholder_color = "#94A3B8"
    chip_bg = "#FF4B4B"
    cap_bg = "#D4EDD8"
    cap_txt = "#031515"
    ok_bg = "#D7EFF1"
    ok_txt = "#317051"
    stat_border = "#EBF4FB"
    table_bg = "#FFFFFF"
    table_head = "#F8F9FB"
else:
    color_scheme = "dark"
    bg = "#0E111A"
    card = "#161B2E"
    inner_card = "#161B2E"
    text = "#FFFFFF"
    muted_text = "#878A9D"
    border = "#2D324F"
    pill_bg = "#161B2E"
    pill_border = "#2D324F"
    pill_hover = "#232A45"
    accent = "#3F4EA8"
    accent_hover = "#4F5FD0"
    input_bg = "#2A314E"
    placeholder_color = "#94A3B8"
    chip_bg = "#FF4B4B"
    cap_bg = "#1A3B2A"
    cap_txt = "#F8FFFF"
    ok_bg = "#102321"
    ok_txt = "#2E9E5B"
    stat_border = "#171C30"
    table_bg = "#FFFFFF"
    table_head = "#F6FAFB"

# ================== 2. MAIN CSS ==================
st.markdown(f"""
<style>
    :root {{
        color-scheme: {color_scheme};
    }}

    [data-testid="stSidebar"],
    [data-testid="collapsedControl"] {{
        display: none !important;
    }}

    [data-testid="stHeader"] {{
        background-color: {bg} !important;
    }}

    .stApp {{
        background-color: {bg} !important;
        color: {text} !important;
        direction: {direction};
        text-align: {text_align};
    }}

    h1, h2, h3, h4, h5, h6 {{
        color: {text} !important;
    }}

    h1 {{
        text-align: center !important;
        font-weight: 800 !important;
        margin-top: 0.2rem !important;
        margin-bottom: 1.2rem !important;
    }}

    /* الأكسباندرات بحواف ناعمة */
    [data-testid="stExpander"],
    [data-testid="stExpander"] details {{
        background-color: {card} !important;
        border: 1px solid {border} !important;
        border-radius: 10px !important;
        margin-bottom: 10px !important;
        overflow: hidden;
    }}

    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] details summary {{
        background-color: {card} !important;
        color: {text} !important;
        font-weight: 600 !important;
        border-bottom: 1px solid {border} !important;
    }}

    [data-testid="stExpander"] summary span,
    [data-testid="stExpander"] summary p {{
        color: {text} !important;
        opacity: 1 !important;
    }}

    [data-testid="stExpander"] details summary svg {{
        fill: {text} !important;
        color: {text} !important;
    }}

    [data-testid="stExpanderDetails"] {{
        background-color: {card} !important;
        color: {text} !important;
    }}

    /* بطاقة المادة */
    .course-card {{
        background-color: {inner_card} !important;
        border: 1px solid {border} !important;
        border-radius: 10px !important;
        padding: 14px 16px !important;
        margin-bottom: 12px !important;
    }}

    /* النصوص والليبل */
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] span,
    .stMarkdown p,
    .stMarkdown strong,
    .stMarkdown span {{
        color: {text} !important;
        opacity: 1 !important;
    }}

    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] p {{
        color: {muted_text} !important;
        opacity: 1 !important;
    }}

    /* حقول الإدخال */
    .stTextInput > div > div,
    .stNumberInput > div > div,
    .stTextArea > div > div {{
        background-color: {input_bg} !important;
        border: 1px solid {border} !important;
        border-radius: 8px !important;
        color: {text} !important;
    }}

    .stTextInput > div > div:focus-within,
    .stNumberInput > div > div:focus-within,
    .stTextArea > div > div:focus-within {{
        border-color: {accent} !important;
        box-shadow: none !important;
    }}

    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea {{
        background-color: {input_bg} !important;
        color: {text} !important;
        border: none !important;
        direction: {direction} !important;
        text-align: {text_align} !important;
    }}

    .stTextInput input::placeholder,
    .stNumberInput input::placeholder,
    .stTextArea textarea::placeholder {{
        color: {placeholder_color} !important;
        opacity: 1 !important;
    }}

    /* قوائم الاختيار selectbox و multiselect بنفس لون حقول الكتابة */
    [data-testid="stSelectbox"] > div > div,
    [data-testid="stMultiSelect"] > div > div,
    [data-testid="stSelectbox"] div[data-baseweb="select"],
    [data-testid="stSelectbox"] div[data-baseweb="select"] > div,
    [data-testid="stMultiSelect"] div[data-baseweb="select"],
    [data-testid="stMultiSelect"] div[data-baseweb="select"] > div,
    div[data-baseweb="select"] > div {{
        background-color: {input_bg} !important;
        color: {text} !important;
        border: 1px solid {border} !important;
        border-radius: 8px !important;
    }}

    [data-testid="stSelectbox"] div[data-baseweb="select"] > div > div,
    [data-testid="stMultiSelect"] div[data-baseweb="select"] > div > div {{
        background-color: {input_bg} !important;
        color: {text} !important;
        border: none !important;
    }}

    [data-testid="stSelectbox"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stSelectbox"] span,
    [data-testid="stSelectbox"] div,
    [data-testid="stMultiSelect"] span,
    [data-testid="stMultiSelect"] div,
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] input {{
        color: {text} !important;
    }}

    div[data-baseweb="select"] [data-baseweb="tag"] {{
        background-color: {chip_bg} !important;
        border-radius: 6px !important;
        color: #FFFFFF !important;
    }}

    div[data-baseweb="select"] [data-baseweb="tag"] span {{
        color: #FFFFFF !important;
    }}

    div[data-baseweb="select"] svg {{
        fill: {text} !important;
        color: {text} !important;
    }}

    /* القائمة المنسدلة المفتوحة (Popover / Listbox) */
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    ul[role="listbox"],
    li[role="option"] {{
        background-color: {input_bg} !important;
        color: {text} !important;
    }}

    li[role="option"]:hover,
    li[aria-selected="true"] {{
        background-color: {bg} !important;
        color: {text} !important;
    }}

    /* الأزرار الأساسية */
    .stButton > button {{
        background-color: {accent} !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
        border: none !important;
        font-weight: 600 !important;
        padding: 0.45rem 1rem !important;
    }}

    .stButton > button:hover {{
        background-color: {accent_hover} !important;
        color: #FFFFFF !important;
    }}

    /* شريط السعة المتبقية */
    .capacity-pill {{
        background-color: {cap_bg};
        color: {cap_txt};
        border-radius: 8px;
        padding: 8px 14px;
        font-weight: 600;
        font-size: 0.9rem;
        margin-top: 8px;
        display: flex;
        align-items: center;
        gap: 8px;
    }}

    /* بطاقات الإحصائيات */
    .stat-card {{
        background-color: {card};
        border: 1px solid {stat_border};
        border-radius: 10px;
        padding: 16px 20px;
        margin-bottom: 12px;
    }}

    .stat-label {{
        color: {muted_text};
        font-size: 0.9rem;
        margin-bottom: 8px;
        text-align: {text_align};
    }}

    .stat-value {{
        color: {text};
        font-size: 1.9rem;
        font-weight: 700;
        text-align: {text_align};
    }}

    /* رسالة التنبيه / النجاح */
    [data-testid="stAlert"] {{
        background-color: {ok_bg} !important;
        border-radius: 10px !important;
    }}

    [data-testid="stAlert"] * {{
        color: {ok_txt} !important;
    }}

    /* تنعيم خانات الأرقام وأزرار + و - */
    [data-testid="stNumberInput"] button {{
        background-color: {input_bg} !important;
        color: {text} !important;
        border: none !important;
    }}

    [data-testid="stNumberInput"] button:hover {{
        background-color: {border} !important;
        color: {text} !important;
    }}

    [data-testid="stNumberInput"] svg {{
        fill: {text} !important;
        color: {text} !important;
    }}

    /* تنسيق الجدول */
    [data-testid="stDataFrame"],
    [data-testid="stDataFrame"] > div {{
        background-color: {table_bg} !important;
        border-radius: 10px !important;
    }}

    /* شريط علوي بدون إطار وأزرار بيضاوية */
    .top-bar-row [data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: transparent !important;
        border: none !important;
        box-shadow: none !important;
        padding: 4px 0px !important;
        margin-bottom: 8px !important;
    }}

    .top-bar-row .stButton > button {{
        background-color: {pill_bg} !important;
        color: {text} !important;
        border: 1px solid {pill_border} !important;
        border-radius: 999px !important;
        padding: 0.35rem 1.25rem !important;
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        min-height: 2.3rem !important;
        height: 2.3rem !important;
        line-height: 1 !important;
        white-space: nowrap !important;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.05) !important;
    }}

    .top-bar-row .stButton > button:hover {{
        background-color: {pill_hover} !important;
        color: {text} !important;
        border-color: {accent} !important;
    }}
</style>
""", unsafe_allow_html=True)

# ================== TOP BAR ==================
st.markdown('<div class="top-bar-row">', unsafe_allow_html=True)
top_bar = st.container(border=False)
with top_bar:
    c_theme, c_lang, c_space = st.columns([1.4, 1.5, 9.1])
    with c_theme:
        if st.button("☀️/🌙", key="theme_toggle_btn"):
            st.session_state.theme = "dark" if st.session_state.theme == "light" else "light"
            st.rerun()
    with c_lang:
        lang_label = "English" if st.session_state.get("lang", "ar") == "ar" else "العربية"
        if st.button(lang_label, key="lang_toggle_btn"):
            st.session_state.lang = "en" if st.session_state.get("lang", "ar") == "ar" else "ar"
            st.rerun()
st.markdown('</div>', unsafe_allow_html=True)

# ================== TITLE ==================
title_dir = "rtl" if st.session_state.lang == "ar" else "ltr"
st.markdown(
    f'<h1 style="text-align: center; direction: {title_dir};">'
    f'{t("🎓 نظام جدولة الاختبارات", "🎓 Exam Scheduler System")}</h1>',
    unsafe_allow_html=True
)

students_db = st.session_state.students_db
rooms_db = st.session_state.rooms_db
levels = list(students_db.keys())

# ================== 1. MANAGE LEVELS & STUDENTS ==================
with st.expander(t("👥 إدارة المستويات والطلاب", "👥 Manage Levels & Students"), expanded=False):

    col_add_lvl, col_del_lvl = st.columns(2)

    with col_add_lvl:
        st.markdown(f"**{t('➕ إضافة مستوى', '➕ Add Level')}**")
        new_lvl = st.text_input(
            t("اسم المستوى الجديد", "New Level Name"),
            key="global_new_lvl",
            placeholder=t("مثال: المستوى 6", "e.g. Level 6")
        )
        if st.button(t("✔ إضافة", "✔ Add"), key="global_add_lvl_btn"):
            if new_lvl.strip() and new_lvl.strip() not in st.session_state.students_db:
                st.session_state.students_db[new_lvl.strip()] = []
                st.rerun()

    with col_del_lvl:
        st.markdown(f"**{t('🗑️ حذف مستوى', '🗑️ Remove Level')}**")
        if levels:
            lvl_to_del = st.selectbox(
                t("اختر مستوى للحذف", "Select level to delete"),
                levels,
                key="del_lvl_select"
            )
            st.caption(
                f"{t('الطلاب', 'Students')}: "
                f"{', '.join(students_db.get(lvl_to_del, [])) or t('لا يوجد', 'None')}"
            )
            if st.button(t("🗑️ حذف", "🗑️ Delete"), key="del_lvl_btn"):
                del st.session_state.students_db[lvl_to_del]
                st.session_state.courses = [c for c in st.session_state.courses if c["level"] != lvl_to_del]
                st.rerun()
        else:
            st.caption(t("لا توجد مستويات", "No levels"))

    st.markdown("---")

    col_add_stu, col_del_stu = st.columns(2)

    with col_add_stu:
        st.markdown(f"**{t('➕ إضافة طالب', '➕ Add Student')}**")
        levels_now = list(st.session_state.students_db.keys())
        if levels_now:
            stu_add_lvl = st.selectbox(
                t("اختر المستوى", "Select Level"),
                levels_now,
                key="stu_add_lvl_select"
            )
            new_stu = st.text_input(
                t("اسم الطالب", "Student Name"),
                key="global_new_stu",
                placeholder=t("مثال: Hana", "e.g. Hana")
            )
            if st.button(t("✔ إضافة", "✔ Add"), key="global_add_stu_btn"):
                if new_stu.strip() and new_stu.strip() not in st.session_state.students_db.get(stu_add_lvl, []):
                    st.session_state.students_db[stu_add_lvl].append(new_stu.strip())
                    st.rerun()
        else:
            st.caption(t("أضف مستوى أولاً", "Add a level first"))

    with col_del_stu:
        st.markdown(f"**{t('🗑️ حذف طالب', '🗑️ Remove Student')}**")
        levels_now = list(st.session_state.students_db.keys())
        if levels_now:
            stu_del_lvl = st.selectbox(
                t("اختر المستوى", "Select Level"),
                levels_now,
                key="stu_del_lvl_select"
            )
            stu_list = st.session_state.students_db.get(stu_del_lvl, [])
            if stu_list:
                stu_to_del = st.selectbox(
                    t("اختر الطالب", "Select Student"),
                    stu_list,
                    key="del_stu_select"
                )
                if st.button(t("🗑️ حذف", "🗑️ Delete"), key="del_stu_btn"):
                    st.session_state.students_db[stu_del_lvl].remove(stu_to_del)
                    st.rerun()
            else:
                st.caption(t("لا يوجد طلاب في هذا المستوى", "No students in this level"))
        else:
            st.caption(t("لا توجد مستويات", "No levels"))

# ================== 2. MANAGE ROOMS ==================
with st.expander(t("🏛️ إدارة القاعات", "🏛️ Manage Rooms"), expanded=False):

    col_add_room, col_del_room = st.columns(2)

    with col_add_room:
        st.markdown(f"**{t('➕ إضافة قاعة', '➕ Add Room')}**")
        new_room_name = st.text_input(
            t("اسم القاعة", "Room Name"),
            key="new_room_name_input",
            placeholder=t("مثال: Hall C", "e.g. Hall C")
        )
        new_room_cap = st.number_input(
            t("السعة", "Capacity"),
            min_value=1,
            max_value=500,
            value=40,
            step=5,
            key="new_room_cap_input"
        )
        if st.button(t("✔ إضافة", "✔ Add"), key="add_room_btn"):
            if new_room_name.strip():
                st.session_state.rooms_db[new_room_name.strip()] = int(new_room_cap)
                st.rerun()

    with col_del_room:
        st.markdown(f"**{t('🗑️ حذف قاعة', '🗑️ Remove Room')}**")
        room_names = list(st.session_state.rooms_db.keys())
        if room_names:
            room_to_del = st.selectbox(
                t("اختر قاعة للحذف", "Select room to delete"),
                room_names,
                key="del_room_select"
            )
            st.caption(f"{t('السعة', 'Capacity')}: {st.session_state.rooms_db.get(room_to_del, 0)}")
            if st.button(t("🗑️ حذف", "🗑️ Delete"), key="del_room_btn"):
                del st.session_state.rooms_db[room_to_del]
                st.rerun()
        else:
            st.caption(t("لا توجد قاعات", "No rooms"))

    if st.session_state.rooms_db:
        st.markdown(f"**📋 {t('القاعات الحالية', 'Current Rooms')}**")
        rooms_df = pd.DataFrame([
            {
                t("القاعة", "Room"): r_name,
                t("السعة", "Capacity"): r_cap
            }
            for r_name, r_cap in st.session_state.rooms_db.items()
        ])
        st.dataframe(rooms_df, use_container_width=True, hide_index=True)

# ================== 3. COURSES ==================
students_db = st.session_state.students_db
rooms_db = st.session_state.rooms_db
levels = list(students_db.keys())
room_names = list(rooms_db.keys())
days_list = ["Sun", "Mon", "Tue", "Wed", "Thu"]
times_list = ["9-10", "11-12", "9-11", "1-3", "3-5"]

with st.expander(t("📚 المواد", "📚 Courses"), expanded=False):

    if st.button(t("➕ إضافة مادة", "➕ Add Course"), key="add_course_exp"):
        st.session_state.courses.append({
            "name": "New Course",
            "level": levels[0] if levels else "",
            "students": [],
            "room": room_names[0] if room_names else "Hall A",
            "day": "Sun",
            "time": "9-10",
        })
        st.rerun()

    to_delete = None

    for i, c in enumerate(st.session_state.courses):
        st.markdown('<div class="course-card">', unsafe_allow_html=True)

        col1, col2, col3, col4 = st.columns([3, 2.5, 4, 0.8])

        with col1:
            st.session_state.courses[i]["name"] = st.text_input(
                t("المادة", "Course"),
                c["name"],
                key=f"n{i}"
            )

        with col2:
            current_level = c["level"] if c["level"] in levels else (levels[0] if levels else "")
            if levels:
                level = st.selectbox(
                    t("المستوى", "Level"),
                    levels,
                    index=levels.index(current_level),
                    key=f"l{i}"
                )
            else:
                level = ""
                st.caption(t("لا توجد مستويات", "No levels"))
            st.session_state.courses[i]["level"] = level

        with col3:
            valid_students = [s for s in c["students"] if s in students_db.get(level, [])]
            selected_students = st.multiselect(
                t("الطلاب", "Students"),
                students_db.get(level, []),
                default=valid_students,
                key=f"s{i}"
            )
            st.session_state.courses[i]["students"] = selected_students

        with col4:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("🗑️", key=f"d{i}"):
                to_delete = i

        r_col1, r_col2, r_col3 = st.columns([3, 3, 2])

        with r_col1:
            current_room = c.get("room") if c.get("room") in room_names else (room_names[0] if room_names else "Hall A")
            if room_names:
                chosen_room = st.selectbox(
                    t("القاعة", "Room"),
                    room_names,
                    index=room_names.index(current_room),
                    key=f"rm{i}"
                )
            else:
                chosen_room = "Hall A"
            st.session_state.courses[i]["room"] = chosen_room

        with r_col2:
            current_day = c.get("day") if c.get("day") in days_list else "Sun"
            chosen_day = st.selectbox(
                t("اليوم", "Day"),
                days_list,
                index=days_list.index(current_day),
                key=f"dy{i}"
            )
            st.session_state.courses[i]["day"] = chosen_day

        with r_col3:
            current_time = c.get("time") if c.get("time") in times_list else "9-10"
            chosen_time = st.selectbox(
                t("الوقت", "Time"),
                times_list,
                index=times_list.index(current_time),
                key=f"tm{i}"
            )
            st.session_state.courses[i]["time"] = chosen_time

        room_cap = rooms_db.get(chosen_room, 40)
        stu_count = len(selected_students)
        rem_cap = room_cap - stu_count

        st.markdown(
            f'<div class="capacity-pill">✅ {stu_count}/{room_cap} '
            f'({t("متبقي", "Remaining")}: {rem_cap})</div>',
            unsafe_allow_html=True
        )

        st.markdown("</div>", unsafe_allow_html=True)

    if to_delete is not None:
        st.session_state.courses.pop(to_delete)
        st.rerun()

# ================== 4. GENERATE ==================
generate = st.button(t("🚀 إنشاء الجدول", "🚀 Generate Schedule"), key="gen_schedule_btn")

if generate:
    active_rooms = dict(st.session_state.rooms_db) if st.session_state.rooms_db else {"Hall A": 50, "Hall B": 40}
    default_slots = [
        f"{c.get('day', 'Sun')} {c.get('time', '9-10')}"
        for c in st.session_state.courses
    ]
    base_slots = [
        "Sun 9-10", "Sun 9-11", "Sun 1-3",
        "Mon 11-12", "Mon 9-11", "Mon 1-3",
        "Tue 9-11", "Tue 1-3",
        "Wed 9-11", "Wed 1-3",
        "Thu 9-11", "Thu 1-3",
    ]
    timeslots = []
    for s in default_slots + base_slots:
        if s not in timeslots:
            timeslots.append(s)

    courses = [c["name"] for c in st.session_state.courses]
    students_map = {c["name"]: c["students"] for c in st.session_state.courses}

    scheduler = ExamScheduler(courses, students_map, active_rooms, timeslots)
    result = scheduler.solve()

    if result:
        st.success(t("✅ تم إنشاء الجدول بدون أي تعارض", "✅ Schedule created with no conflicts"))

        used_rooms = {room for _, room in result.values()}
        used_slots = {slot for slot, _ in result.values()}
        active_levels = {c["level"] for c in st.session_state.courses if c.get("level")}

        s1, s2, s3, s4 = st.columns(4)
        with s1:
            st.markdown(
                f'<div class="stat-card"><div class="stat-label">{t("المواد المجدولة", "Scheduled Courses")}</div>'
                f'<div class="stat-value">{len(result)}</div></div>',
                unsafe_allow_html=True
            )
        with s2:
            st.markdown(
                f'<div class="stat-card"><div class="stat-label">{t("المستويات", "Levels")}</div>'
                f'<div class="stat-value">{len(active_levels)}</div></div>',
                unsafe_allow_html=True
            )
        with s3:
            st.markdown(
                f'<div class="stat-card"><div class="stat-label">{t("القاعات المستخدمة", "Rooms Used")}</div>'
                f'<div class="stat-value">{len(used_rooms)}</div></div>',
                unsafe_allow_html=True
            )
        with s4:
            st.markdown(
                f'<div class="stat-card"><div class="stat-label">{t("الأوقات المستخدمة", "Timeslots Used")}</div>'
                f'<div class="stat-value">{len(used_slots)}</div></div>',
                unsafe_allow_html=True
            )

        rows = []
        for c in st.session_state.courses:
            c_name = c["name"]
            if c_name in result:
                slot, room = result[c_name]
                cap = active_rooms.get(room, 0)
                st_list = c.get("students", [])
                rows.append({
                    t("المادة", "Course"): c_name,
                    t("المستوى", "Level"): c.get("level", ""),
                    t("الوقت", "Time"): slot,
                    t("القاعة", "Room"): room,
                    t("السعة", "Capacity"): cap,
                    t("عدد الطلاب", "Students"): len(st_list),
                })

        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
    else:
        st.error(t(
            "❌ تعذر إنشاء الجدول. تحقق من البيانات.",
            "❌ Could not create a schedule. Please check your data."
        ))