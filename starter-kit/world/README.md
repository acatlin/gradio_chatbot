# Quillon Espresso: the company behind your support bot

> **Invented for teaching.** Quillon Espresso, its machines, part numbers, error codes, firmware,
> serial numbers and policies are all invented for this course. Any resemblance to a real company is
> accidental. Web addresses use the reserved `.example` domain, so none of them goes anywhere.

Quillon Espresso makes home espresso machines and a grinder, and sells them in the UK, the EU, the
US and Australia. Its support desk answers questions about setting up, cleaning, error codes, parts
and the warranty. The desk wants an assistant on its help page that answers the routine questions
well, and hands everything else to a person.

You build that assistant in this module. Later modules give it a real retriever (RAG), then a
knowledge graph (GraphRAG), and evaluate it with traces in Arize Phoenix. The files in this folder
are the material all of that works from, so keep them as they are.

## The products

| Model | What it is | Since | Wi-Fi | Firmware | Basket | Water filter |
|---|---|---|---|---|---|---|
| Quillon Arc | Single-boiler espresso machine | 2021 | No | Service centre only | 58 mm | QF-2 |
| Quillon Arc Pro | The Arc with a pressure gauge and a four-hole steam tip | 2023 | No | Service centre only | 58 mm | QF-2 |
| Quillon Duo | Dual-boiler machine, water tank or plumbed in | 2022 | Yes | D line, by app | 58 mm | QF-2 (tank), QF-P (plumbed) |
| Quillon Mini | Compact thermoblock machine | 2024 | Yes | M line, by app | 54 mm | QF-1 |
| Quillon Mill 54 | Flat-burr grinder, 54 mm burrs | 2022 | No | None | n/a | n/a |

## Serial numbers

Every machine has a serial number on a label under the drip tray, in the form
`Q<model>-<YY>-<MM>-<number>`: `QA` Arc, `QP` Arc Pro, `QD` Duo, `QM` Mini, `QG` Mill 54. The year
and month are when the machine was made. `QD-22-11-04821` is a Duo made in November 2022.

## What is in this folder

| File | What it holds |
|---|---|
| `policies.md` | What the support assistant may and may not do. Your system prompt starts here. |
| `help/HC-*.md` | Fifteen help-centre articles: the facts the assistant may use. |
| `golden-questions.jsonl` | Seventeen questions with what a good answer must contain. Assignment 3 runs them. The checks are string checks, and string checks can be wrong: telling a wrong answer from a wrong check is part of assignment 3. |

The help desk's own rule: if an answer is not in a help article, the assistant says it does not know
and offers a person. It never guesses a part number, a price or a firmware version.
