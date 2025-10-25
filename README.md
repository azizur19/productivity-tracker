# Productivity Tracker (Python + Tkinter)

A simple and effective **study productivity tracker** that helps you record your daily working hours across multiple task categories such as:
- Study (Technical / Non‑technical)
- Project Work
- Income Hour
- Any custom task you add

You can track time using a built‑in stopwatch and store daily progress in a persistent text file automatically.

---

## ✅ Features

| Feature | Description |
|--------|-------------|
| Stopwatch Timer | Track time in HH:MM:SS |
| Dark Mode UI | Less strain on eyes |
| Multiple Task Support | Create and track as many tasks as you need |
| Auto Daily Record Update | If a date already exists, the new time is added |
| Persistent Data | All logs stored in a simple `.txt` file |
| Real‑time Summary | Shows total tracked hours for each task |
| Start, Pause, Reset, Record | Full stopwatch control |
| Screens Navigation | Back to dashboard from task view |

---

## 📂 Project Structure

```
productivity_tracker/
│
├── tasks.txt        # Data storage (auto created if not exist)
├── main.py          # Run this file to start the tracker
└── README.md        # You are here
```

---

## 🛠️ Requirements

- Python 3.x
- No external libraries needed (Tkinter is built‑in)

---

## ▶️ How to Run

1. Clone the repository:
   ```sh
   git clone https://github.com/azizur19/productivity-tracker.git
   ```

2. Navigate to folder:
   ```sh
   cd productivity-tracker
   ```

3. Run the app:
   ```sh
   python main.py
   ```

---

## 📝 Data Format

Data is stored in `tasks.txt` automatically in this format:

```
CreationDate | WorkName | h=3.78; 24.10.2025 | h=2.80; 25.10.2025
```

Example:
```
24.10.2025 | Income Hour | h=3.78; 24.10.2025 | h=2.80; 25.10.2025
24.10.2025 | Study Technical | h=1.25; 25.10.2025
```

You can manually modify file if needed.

---

## 🚀 Future Enhancements (Planned)

- Weekly, Monthly analytics graph
- Better UI elements (custom buttons)
- SQLite database instead of text file
- Export report to Excel/PDF
- Categories with icons

---

## 🤝 Contributing

Contributions are welcome.
Feel free to fork the repo, improve the features, and submit a pull request.

---

## 🧑‍💻 Author

Created by [**ar_titumir**](https://github.com/azizur19)  
If this tool helps your productivity, please give a ⭐ on GitHub.

---

Happy studying and stay productive!
