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
* **Home Screen:** `home-light-ar.png.png`
* **Levels Add & Delete:** `levels-add-delete-ar.png.png`
* **Students Add & Delete:** `students-add-delete-ar.png.png`
* **Rooms Management:** `rooms-managear.png.png`
* **Rooms Table:** `rooms-table-ar.png.png`
* **Courses (First):** `courses-first-ar.png.png`
* **Courses (Second):** `courses-second-ar.png.png`
* **Schedule Result:** `schedule-result-ar.png.png`

#### English
* **Home Screen:** `home-light-en.png.png`
* **Levels Management:** `levels-manage-en.png.png`
* **Rooms Management:** `rooms-manage-en.png.png`
* **Rooms Table:** `rooms-table-en.png.png`
* **Course Card:** `courses-card-en.png.png`
* **Schedule Result:** `schedule-result-en.png.png`

---

### 🌙 Dark Mode

#### Arabic
* **Home Screen:** `home-dark-ar.png.png`
* **Levels & Students Management:** `levels-students-manage-ar-dark.png.png`
* **Rooms Management & Table:** `rooms-manage-table-ar-dark.png.png`
* **Courses Management & Cards:** `courses-manage-cards-ar-dark.png.png`
* **Schedule Result & Stats:** `schedule-result-stats-ar-dark.png.png`

#### English
* **Home Screen:** `home-dark-en.png.png`
* **Levels Management:** `levels-manage-dark-en.png.png`
* **Rooms Management:** `rooms-manage-dark-en.png.png`
* **Courses Management:** `courses-manage-dark-en.png.png`
* **Schedule Result:** `schedule-result-dark-en.png.png`

</details>


---

## 👥 Team Members
* **1:** Abrar Ibrahim
* **2:** Elan Almajmaj
* **3:** Manar Alsubaihi
* **4:** Noor Alwakel
