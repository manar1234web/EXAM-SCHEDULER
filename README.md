# 🎓 Exam Scheduler System

## 📌 Overview
An interactive **Streamlit** application for generating conflict-free exam schedules across students, rooms, and timeslots, featuring both light and dark modes as well as Arabic and English support.

---

## ✨ Features
* **Conflict Prevention:** Prevents scheduling two exams on the same day for the same student and avoids double-booking a room in the same timeslot.
* **Smart Scheduling Algorithm:** Uses **Backtracking** with the **MRV** heuristic to reduce search dead-ends, along with automatic timeslot expansion (`expand_timeslots`) when needed.
* **Capacity Awareness:** Tracks remaining room capacity and accounts for room size when assigning exams.
* **Full Data Management:** Easily add or delete study levels, students, rooms, and courses within a structured interface.
* **Summary Stats & Final Schedule:** Displays quick metrics (scheduled courses, levels, rooms used, and timeslots used) alongside the generated exam table.
* **Instant Theme & Language Switch:** Top bar controls for switching between light/dark modes and Arabic/English with automatic layout direction adjustment.

---

## 📸 Screenshots

<details>
<summary>Click to expand or collapse UI screenshots</summary>

### ☀️ Light Mode

#### Arabic
* **Home (`home-ar-light`):**
  ![Home (`home-ar-light`)](1..png)
* **Levels & Students Manage (`levels-students-manage-ar-light`):**
  ![Levels & Students Manage (`levels-students-manage-ar-light`)](02.png)
* **Rooms Manage & Table (`rooms-manage-table-ar-light`):**
  ![Rooms Manage & Table (`rooms-manage-table-ar-light`)](03.png)
* **Courses Manage & Cards (`courses-manage-cards-ar-light`):**
  ![Courses Manage & Cards (`courses-manage-cards-ar-light`)](04.png)
* **Schedule Result & Stats (`schedule-result-stats-ar-light`):**
  ![Schedule Result & Stats (`schedule-result-stats-ar-light`)](05.png)

#### English
* **Home (`home-en-light`):**
  ![Home (`home-en-light`)](06.png)
* **Levels & Students Manage (`levels-students-manage-en-light`):**
  ![Levels & Students Manage (`levels-students-manage-en-light`)](07.png)
* **Rooms Manage & Table (`rooms-manage-table-en-light`):**
  ![Rooms Manage & Table (`rooms-manage-table-en-light`)](08.png)
* **Courses Manage & Cards (`courses-manage-cards-en-light`):**
  ![Courses Manage & Cards (`courses-manage-cards-en-light`)](09.png)
* **Schedule Result & Stats (`schedule-result-stats-en-light`):**
  ![Schedule Result & Stats (`schedule-result-stats-en-light`)](10.png)

---

### 🌙 Dark Mode

#### Arabic
* **Home (`home-ar-dark`):**
  ![Home (`home-ar-dark`)](home-dark-ar.png.png)
* **Levels & Students Manage (`levels-students-manage-ar-dark`):**
  ![Levels & Students Manage (`levels-students-manage-ar-dark`)](levels-students-manage-ar-dark.png.png)
* **Rooms Manage & Table (`rooms-manage-table-ar-dark`):**
  ![Rooms Manage & Table (`rooms-manage-table-ar-dark`)](rooms-manage-table-ar-dark.png.png)
* **Courses Manage & Cards (`courses-manage-cards-ar-dark`):**
  ![Courses Manage & Cards (`courses-manage-cards-ar-dark`)](courses-manage-cards-ar-dark.png.png)
* **Schedule Result & Stats (`schedule-result-stats-ar-dark`):**
  ![Schedule Result & Stats (`schedule-result-stats-ar-dark`)](schedule-result-stats-ar-dark.png.png)

#### English
* **Home (`home-en-dark`):**
  ![Home (`home-en-dark`)](home-dark-en.png.png)
* **Levels & Students Manage (`levels-manage-dark-en`):**
  ![Levels & Students Manage (`levels-manage-dark-en`)](levels-manage-dark-en.png.png)
* **Rooms Manage & Table (`rooms-manage-dark-en`):**
  ![Rooms Manage & Table (`rooms-manage-dark-en`)](rooms-manage-dark-en.png.png)
* **Courses Manage & Cards (`courses-manage-dark-en`):**
  ![Courses Manage & Cards (`courses-manage-dark-en`)](courses-manage-dark-en.png.png)
* **Schedule Result & Stats (`schedule-result-dark-en`):**
  ![Schedule Result & Stats (`schedule-result-dark-en`)](schedule-result-dark-en.png.png)

</details>

---

## 👥 Team Members
* **1:** Abrar Ibrahim
* **2:** Elan Almajmaj
* **3:** Manar Alsubaihi
* **4:** Noor Alwakel
