"""People Guide: a local, fictional employee-assistant prototype."""
import json
import re
from datetime import date
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent


def load_guides():
    with (DATA_DIR / "guides.json").open(encoding="utf-8") as file:
        return json.load(file)


def find_guides(question, guides):
    words = set(re.findall(r"[a-z]+", question.lower()))
    scored = [(len(words.intersection(guide["keywords"])), guide) for guide in guides]
    return [guide for score, guide in sorted(scored, key=lambda item: item[0], reverse=True) if score]


class DemoTrainingConnector:
    """Example of a connector; it has no access to real employee records."""

    def outstanding(self):
        return [
            {"course": "Information security essentials", "due": "2027-03-31"},
            {"course": "Working safely", "due": "2027-04-30"},
        ]


class DemoLeaveConnector:
    """Simulate submission; requests are not saved or sent anywhere."""

    def submit(self, start, end):
        return f"SIMULATED request for {start} to {end}. Nothing was sent or saved."


def read_date(prompt):
    while True:
        value = input(prompt).strip()
        if value.lower() in {"cancel", "quit"}:
            return None
        try:
            return date.fromisoformat(value)
        except ValueError:
            print("Please use YYYY-MM-DD, or type cancel.")


def request_leave(connector):
    print("This is a simulation. Enter dates as YYYY-MM-DD, or type cancel.")
    start = read_date("First day: ")
    if start is None:
        print("Cancelled; nothing submitted.")
        return
    end = read_date("Last day: ")
    if end is None:
        print("Cancelled; nothing submitted.")
        return
    if end < start:
        print("The last day cannot be before the first day; nothing submitted.")
        return
    confirmation = input(f"Simulate a holiday request from {start} to {end}? Type yes to confirm: ")
    if confirmation.strip().lower() == "yes":
        print(connector.submit(start, end))
    else:
        print("Cancelled; nothing submitted.")


def show_training(connector, guides):
    print("\nFictional employee's outstanding training:")
    for item in connector.outstanding():
        print(f"- {item['course']}: due {item['due']}")
    for guide in find_guides("training", guides):
        print(f"Training portal (placeholder): {guide['link']}")


def main():
    guides = load_guides()
    training = DemoTrainingConnector()
    leave = DemoLeaveConnector()
    print("People Guide — local fictional demo. Links are placeholders; no real systems are connected.")
    print("Ask about a topic, type 'my training', 'request holiday', or 'quit'.")
    while True:
        try:
            question = input("\nYou: ").strip()
            if question.lower() in {"quit", "exit"}:
                break
            if question.lower() == "my training":
                show_training(training, guides)
            elif question.lower() == "request holiday":
                request_leave(leave)
            else:
                matches = find_guides(question, guides)
                if not matches:
                    print("No matching guide found. Try different words or contact HR support.")
                for guide in matches:
                    print(f"\n{guide['title']}\n{guide['guidance']}\nContact: {guide['contact']}\nExample link: {guide['link']}\nSource: fictional guides.json")
        except (EOFError, KeyboardInterrupt):
            break
    print("\nGoodbye! Nothing was sent to a real system.")


if __name__ == "__main__":
    main()
