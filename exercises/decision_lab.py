"""A local, fictional ethics discussion exercise."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Scenario:
    title: str
    prompt: str
    question: str


SCENARIOS = (
    Scenario("A pharmacy alert", "A fictional pharmacy receives an automated face-match alert about a shopper collecting medication. Staff have no independent information about wrongdoing.", "How can the shopper be treated fairly while uncertainty remains?"),
    Scenario("Uneven exposure", "A retailer proposes an automated screening program for a small group of stores. The selected neighborhoods would bear most of the surveillance burden.", "What would a fair comparison of benefits and burdens require?"),
    Scenario("A vendor promise", "A vendor claims its system will reduce losses. The review group has no evidence of benefit in the proposed setting, and staff have raised concerns.", "What evidence or alternatives should the group discuss?"),
)
RESPONSES = {
    "1": ("Pause for review", "Who has authority to pause the decision, and what would justify reconsideration?"),
    "2": ("Explore an alternative", "Which less intrusive options could address the underlying problem?"),
    "3": ("Request more evidence", "What evidence is missing, and whose experience should be included?"),
}


def response_for(choice: str) -> tuple[str, str] | None:
    return RESPONSES.get(choice)


def main() -> None:
    print("AI ethics discussion lab — fictional scenarios")
    for index, scenario in enumerate(SCENARIOS, 1):
        print(f"{index}. {scenario.title}")
    choice = input("Choose a scenario (1–3): ").strip()
    if choice not in {"1", "2", "3"}:
        print("Please choose 1, 2, or 3 when you run the lab.")
        return
    scenario = SCENARIOS[int(choice) - 1]
    print(f"\n{scenario.title}\n{scenario.prompt}\n\n{scenario.question}")
    for key, (title, _) in RESPONSES.items():
        print(f"{key}. {title}")
    response = response_for(input("Choose a response (1–3): ").strip())
    if response is None:
        print("Please choose 1, 2, or 3 when you run the lab.")
        return
    print(f"\n{response[0]}\nDiscuss: {response[1]}")
    print("Consider dignity, fairness, consequences, and accountability.")


if __name__ == "__main__":
    main()
