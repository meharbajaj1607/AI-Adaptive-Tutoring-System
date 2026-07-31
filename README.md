AI-Adaptive-Tutoring-System
An AI-powered adaptive tutoring system that personalizes learning in Japanese and Physics using Bayesian Knowledge Tracing (BKT), explainable AI, and an interactive Streamlit interface. Built collaboratively as a team project

AI Adaptive Tutoring System

Overview
AI Adaptive Tutoring System is a web-based learning platform that personalizes the learning experience for students. It uses **Bayesian Knowledge Tracing (BKT)** to estimate the learner's knowledge level and adapts the difficulty of questions accordingly.
The application currently supports **Japanese** and **Physics** learning. Students receive adaptive questions, instant feedback, and can continue learning from where they left off through saved progress.
This project was developed collaboratively as part of an academic project.
---
Features
* Adaptive learning using Bayesian Knowledge Tracing (BKT)
* Personalized question selection based on learner performance
* Supports Japanese and Physics learning
* Physics topic selection before starting
* Explainable AI feedback after each answer
* Progress tracking and mastery estimation
* Automatic saving and loading of learner progress
* Interactive user interface using Streamlit
---
Tech Stack
* Python
* Streamlit
* JSON
* Bayesian Knowledge Tracing (BKT)
---
Project Structure

AI-Adaptive-Tutoring-System/
│
├── app.py
├── ai_logic.py
├── extract_json.py
├── question_bank.json
└── README.md
---
How to Run
1. Clone the repository
  git clone https://github.com/your-username/AI-Adaptive-Tutoring-System.git
  cd AI-Adaptive-Tutoring-System

2. Install dependencies
  pip install streamlit

3. Generate the question bank (if required)
  python extract_json.py

4. Run the application
  streamlit run app.py
---
How It Works
1. Choose a subject (Japanese or Physics).
2. If Physics is selected, choose a learning domain.
3. Answer adaptive multiple-choice questions.
4. The system updates the learner's mastery using Bayesian Knowledge Tracing.
5. Based on performance, the AI adjusts future questions.
6. Progress is automatically saved so learning can continue later.
---
Future Improvements
* Add more learning subjects
* Include graphical progress analytics
* Support descriptive questions
* Integrate voice-based learning
* Improve AI recommendations using machine learning
---
Contributors
This project was developed collaboratively as part of an academic project.
Contributions
Both team members collaboratively designed, developed, tested, and integrated the AI adaptive tutoring system, including the adaptive learning logic, Streamlit interface, Bayesian Knowledge Tracing implementation, progress tracking, and overall system architecture.
**My primary responsibility:** Japanese learning module, including the Japanese question bank and learning content.
**Teammate's primary responsibility:** Physics learning module, including the Physics question bank and learning content.
