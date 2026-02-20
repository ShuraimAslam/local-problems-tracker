# Local AI Problems Tracker

A lightweight, offline tool to track coding problems solved on platforms like **LeetCode, CodeChef, AtCoder, and HackerRank** using **natural language input**.

The system uses a **local LLM (Ollama + phi-3:mini)** to convert plain English into structured data and store it in an Excel file.

---

## Features

- 🗣️ Natural language (chat-style) input
- 🔒 Fully local and offline
- 📊 Excel-based tracking
- 💾 Optimized for low-RAM systems
- ⚡ Simple and fast daily usage

---

## Project Structure

```
problems-tracker/
├── problems_agent.py
├── problems_excel.py
├── init_problems_excel.py
├── problems_tracker.xlsx (gitignored)
└── README.md
```

---

## Usage

Run the tracker:

```bash
python problems_agent.py
```

Enter problems like:

```
Solved DFS medium on LeetCode under graphs
Solved BFS hard on CodeChef under graphs
```

Type `exit` to stop.

Each entry is automatically added to the Excel file.

---

## Notes

- Excel file is intentionally excluded from the repository
- Designed for single-user, local usage
- No external API calls required

---

## Quick Start

1. Ensure you have **Ollama** running with the `phi-3:mini` model
2. Run `python problems_agent.py`
3. Start entering your problems in natural language
4. Your progress is automatically saved to Excel
