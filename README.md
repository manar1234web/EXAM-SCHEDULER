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
* **Home Screen:** `home-ar-light.png`
* **Levels & Students Management:** `levels-students-manage-ar-light.png`
* **Rooms Management & Table:** `rooms-manage-table-ar-light.png`
* **Courses Management & Cards:** `courses-manage-cards-ar-light.png`
* **Generated Schedule & Stats:** `schedule-result-stats-ar-light.png`

#### English
* **Home Screen:** `home-en-light.png`
* **Levels & Students Management:** `levels-students-manage-en-light.png`
* **Rooms Management & Table:** `rooms-manage-table-en-light.png`
* **Courses Management & Cards:** `courses-manage-cards-en-light.png`
* **Generated Schedule & Stats:** `schedule-result-stats-en-light.png`

---

### 🌙 Dark Mode

#### Arabic
* **Home Screen:** `home-ar-dark.png`
* **Levels & Students Management:** `levels-students-manage-ar-dark.png`
* **Rooms Management & Table:** `rooms-manage-table-ar-dark.png`
* **Courses Management & Cards:** `courses-manage-cards-ar-dark.png`
* **Generated Schedule & Stats:** `schedule-result-stats-ar-dark.png`

#### English
* **Home Screen:** `home-en-dark.png`
* **Levels & Students Management:** `levels-students-manage-en-dark.png`
* **Rooms Management & Table:** `rooms-manage-table-en-dark.png`
* **Courses Management & Cards:** `courses-manage-cards-en-dark.png`
* **Generated Schedule & Stats:** `schedule-result-stats-en-dark.png`

</details>

---

## 👥 Team Members
* **1:** Abrar Ibrahim
* **2:** Elan Almajmaj
* **3:** Manar Alsubaihi
* **4:** Noor Alwakel
