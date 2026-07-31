import random
import json
import os

def load_question_bank(filename="question_bank.json"):
    """Loads the question bank and converts level keys back to integers."""
    with open(filename, 'r', encoding='utf-8') as f:
        raw_bank = json.load(f)

    formatted_bank = {}
    for domain, levels in raw_bank.items():
        # Convert string keys from JSON back to integers
        formatted_bank[domain] = {
            int(level_num): questions
            for level_num, questions in levels.items()
        }

    return formatted_bank

class LearningAgent:

    def __init__(self, full_bank, domain, level_range=None):
        self.full_bank = full_bank
        self.domain = domain
        
        # Determine valid levels based on subdomain selection
        if level_range:
            self.valid_levels = [lvl for lvl in full_bank[domain].keys() if level_range[0] <= lvl <= level_range[1]]
            baseline = min(self.valid_levels)
        else:
            self.valid_levels = list(full_bank[domain].keys())
            baseline = min(self.valid_levels)
            
        self.highest_unlocked_level = baseline
        self.current_level = baseline

        # Mastery as probability (Prior probability P(L_0) starts at 0.3)
        self.mastery = {level: 0.3 for level in self.valid_levels}
        
        # History tracking for analytics
        self.history = {
            level: {"correct": 0, "attempts": 0}
            for level in self.valid_levels
        }

        # Queue to track recently asked questions (Cooldown mechanism)
        self.recent_questions = []
        self.cooldown_size = 5 # Prevents asking the same question for the next 5 turns

        # Bayesian Knowledge Tracing (BKT) Parameters
        self.slip = 0.1       # P(Slip): Knows it, but makes a mistake
        self.guess = 0.2      # P(Guess): Doesn't know it, but guesses correctly
        self.transition = 0.15 # P(Transition): Learns it during the step

        self.goal_threshold = 0.85
        self.min_attempts_per_level = 10 # Enforce at least 10 questions per level

    # ===============================
    # PERFORMANCE ELEMENT
    # ===============================
    def choose_question(self):
        # Only look at unlocked levels
        available_levels = [
            lvl for lvl in self.mastery
            if lvl <= self.highest_unlocked_level
        ]

        # Target the weakest link (lowest mastery probability)
        self.current_level = min(available_levels, key=lambda lvl: self.mastery[lvl])

        level_questions = self.full_bank[self.domain][self.current_level]

        # Filter out recently asked questions to enforce cooldown
        available_questions = [q for q in level_questions if q["question"] not in self.recent_questions]
        
        # Fallback in case the question pool is very small and all are in cooldown
        if not available_questions:
            available_questions = level_questions

        selected_question = random.choice(available_questions)

        # Add to recent questions queue and manage queue size
        self.recent_questions.append(selected_question["question"])
        if len(self.recent_questions) > self.cooldown_size:
            self.recent_questions.pop(0)

        return selected_question

    # ===============================
    # CRITIC
    # ===============================
    def evaluate(self, question, user_answer):
        correct = (user_answer.upper() == question["answer"])

        # Update history
        self.history[self.current_level]["attempts"] += 1
        if correct:
            self.history[self.current_level]["correct"] += 1

        # Apply purely statistical learning
        self._bayesian_update(correct)

        return correct

    # ===============================
    # BAYESIAN KNOWLEDGE TRACING (BKT)
    # ===============================
    def _bayesian_update(self, correct):
        p_L = self.mastery[self.current_level]

        if correct:
            numerator = p_L * (1 - self.slip)
            denominator = numerator + (1 - p_L) * self.guess
        else:
            numerator = p_L * self.slip
            denominator = numerator + (1 - p_L) * (1 - self.guess)

        p_L_given_evidence = numerator / denominator if denominator != 0 else 0
        p_new = p_L_given_evidence + (1 - p_L_given_evidence) * self.transition

        self.mastery[self.current_level] = max(0.0, min(1.0, p_new))

    # ===============================
    # ADAPTIVE LEVEL PROGRESSION
    # ===============================
    def adapt(self):
        # Check if mastery threshold is met AND minimum attempts are satisfied
        has_mastery = self.mastery[self.highest_unlocked_level] >= self.goal_threshold
        has_min_attempts = self.history[self.highest_unlocked_level]["attempts"] >= self.min_attempts_per_level

        if has_mastery and has_min_attempts:
            next_level = self.highest_unlocked_level + 1

            if next_level in self.valid_levels:
                self.highest_unlocked_level = next_level

    # ===============================
    # EXPLAINABLE AI (XAI) MODULE
    # ===============================
    def generate_xai_report(self, correct):
        p = self.mastery[self.current_level]
        attempts = self.history[self.current_level]["attempts"]
        
        report = "\nAI DECISION RATIONALE (XAI):"
        if correct:
            report += f"\n- Evidence: User answered correctly. Posterior mastery updated to {p:.2f}."
            if p >= self.goal_threshold and attempts >= self.min_attempts_per_level:
                report += f"\n- Action: Mastery threshold ({self.goal_threshold}) and minimum empirical evidence ({self.min_attempts_per_level} attempts) achieved. Unlocking higher concepts."
            elif p >= self.goal_threshold and attempts < self.min_attempts_per_level:
                report += f"\n- Action: Mastery probability is high, but waiting for more empirical evidence (Attempt {attempts}/{self.min_attempts_per_level})."
            else:
                report += "\n- Action: Mastery increasing, but threshold not met. Will continue testing this difficulty."
        else:
            report += f"\n- Evidence: User answered incorrectly. BKT model attributes this to a slip ({self.slip}) or lack of knowledge."
            report += f"\n- Adjustment: Posterior mastery decreased to {p:.2f}."
            report += "\n- Action: AI will prioritize foundational concepts. (Note: This question is now in cooldown and will not be immediately repeated)."
            
        return report

    # ===============================
    # MODEL CHECKPOINTING
    # ===============================
    def save_model(self, filename="user_model.json"):
        model_state = {
            "domain": self.domain,
            "highest_unlocked_level": self.highest_unlocked_level,
            "mastery": self.mastery,
            "history": self.history,
            "valid_levels": self.valid_levels
        }
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(model_state, f, indent=4)

    def load_model(self, filename="user_model.json"):
        if not os.path.exists(filename):
            return False
            
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                model_state = json.load(f)
            
            # Only load if the domain and sub-domain (valid levels) match what the user selected
            if model_state["domain"] == self.domain and model_state.get("valid_levels") == self.valid_levels:
                self.highest_unlocked_level = model_state["highest_unlocked_level"]
                self.mastery = {int(k): v for k, v in model_state["mastery"].items()}
                self.history = {int(k): v for k, v in model_state["history"].items()}
                return True
        except Exception as e:
            print(f"Error loading model: {e}")
            
        return False

    # ===============================
    # GLOBAL GOAL CONDITION
    # ===============================
    def goal_achieved(self):
        max_level = max(self.valid_levels)
        return (
            self.mastery[max_level] >= self.goal_threshold
            and self.history[max_level]["attempts"] >= self.min_attempts_per_level
            and all(self.mastery[lvl] >= 0.65 for lvl in self.valid_levels)
        )

# ===============================
# MAIN EXECUTION LOOP
# ===============================
def run_agent():
    try:
        full_bank = load_question_bank()
    except FileNotFoundError:
        print("Error: Could not find 'question_bank.json'. Make sure it is in the same folder.")
        return

    print("\n==================================")
    print("INTELLIGENT TUTORING SYSTEM")
    print("==================================")
    print("Available Domains:", list(full_bank.keys()))
    domain = input("Select Domain: ").strip()

    if domain not in full_bank:
        print("Invalid domain selected.")
        return

    level_range = None
    
    # Handle Physics Subdomains natively
    if domain == "Physics":
        print("\nSelect Physics Subdomain:")
        print("1. Electrostatics (Levels 1-6)")
        print("2. Electric Field and Potential (Levels 7-12)")
        print("3. Magnetism (Levels 13-18)")
        sub_choice = input("Enter 1, 2, or 3: ").strip()
        
        if sub_choice == "1":
            level_range = (1, 6)
        elif sub_choice == "2":
            level_range = (7, 12)
        elif sub_choice == "3":
            level_range = (13, 18)
        else:
            print("Invalid subdomain choice.")
            return

    # Initialize Agent with level constraints
    agent = LearningAgent(full_bank, domain, level_range)

    if agent.load_model():
        print("Previous AI Model Weights Loaded. Welcome back!")
    else:
        print("New AI Model Initialized. Starting fresh.")
        
    print("----------------------------------")

    while True:
        question = agent.choose_question()

        print(f"\n[ Target Level: {agent.current_level} | Probability of Mastery: {agent.mastery[agent.current_level]:.2f} | Attempts: {agent.history[agent.current_level]['attempts']}/10 ]")
        print("Q:", question["question"])
        print("----------------------------------")

        for key, value in question["options"].items():
            print(f"{key}: {value}")

        answer = input("\nYour answer (A/B/C/D) or 'Q' to save & quit: ").strip().upper()

        if answer == "Q":
            agent.save_model()
            print("\nModel state saved. Session Ended.")
            break

        if answer not in ["A", "B", "C", "D"]:
            print("Invalid option. Please enter A, B, C, or D.")
            continue

        # Evaluate Answer
        correct = agent.evaluate(question, answer)

        if correct:
            print("\nCorrect Answer!")
        else:
            print("\nIncorrect Answer.")
            print("Explanation:", question["explanation"])

        # Adapt levels
        agent.adapt()

        # Display XAI Report
        print(agent.generate_xai_report(correct))

        # Save model after every question to prevent data loss on crash
        agent.save_model()

        # Check global goal
        if agent.goal_achieved():
            print("\n🎉 FINAL LEARNING GOAL ACHIEVED!")
            print(f"The Bayesian Model indicates you have mastered all concepts in this domain with empirical validation.")
            break

if __name__ == "__main__":
    run_agent()