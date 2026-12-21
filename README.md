<div align="center">

<img src="assets/cover.svg" alt="When a Face Match Becomes an Accusation" width="100%" />

## When a Face Match Becomes an Accusation

**Rite Aid · Facial recognition · AI ethics & consumer protection**

A case study about the human consequences of automated suspicion.

[Start the case](docs/case-study.md) · [Explore the ethics](docs/ethical-lenses.md) · [Try the exercise](exercises/README.md)

</div>

---

Imagine walking into a pharmacy for a prescription. A staff member receives an automated alert linking you to someone on a watchlist. What should happen next? Who has to prove the match is right, and who carries the cost if it is wrong?

This project explores the FTC’s allegations about Rite Aid’s facial-recognition program and the 2024 stipulated order. It brings together the public record, ethical reasoning, and practical questions for anyone evaluating high-impact AI. A similarity alert alone does not establish wrongdoing.

## Explore the case

| Read | What you’ll find |
|---|---|
| [Case study](docs/case-study.md) | Timeline, reported workflow, and the limits of the evidence |
| [Ethical lenses](docs/ethical-lenses.md) | Four ways to reason about harm, dignity, fairness, and character |
| [Compliance map](docs/compliance.md) | FTC Act, the prior order, and what the settlement requires |
| [Human impact](docs/human-impact.md) | Stakeholders, unequal burdens, and routes for redress |
| [Responsible decisions](docs/decision-guide.md) | Questions for a review committee and a worked example |
| [Discussion lab](exercises/README.md) | A runnable, fictional decision exercise and reflection prompts |
| [Review worksheet](templates/review.md) | A reusable meeting template |
| [Sources](docs/sources.md) | Primary records, research, and reading notes |

## Run the discussion lab

Requires Python 3.10 or later. No external packages are needed.

```bash
python3 exercises/decision_lab.py
python3 -m unittest discover -s tests
```

Choose a fictional scenario, record a decision, and compare your reasoning with the discussion notes. The exercise does not score people or determine whether a real deployment is lawful.

## Reading the evidence

The FTC’s complaint presents allegations. The stipulated order sets obligations for the parties; it is not a trial verdict. NIST’s research examines algorithms in general and does not validate or measure Rite Aid’s particular system. See the [source guide](docs/sources.md) for details.

## Why this matters

A mistaken alert can change how someone is treated in a place they depend on. Good governance starts by asking whose experience is missing from the decision and whether those people can question it.

This is an educational case study. It contains no real biometric data and offers no legal advice.
