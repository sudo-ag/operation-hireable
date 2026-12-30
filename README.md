# ⚔️ OPERATION: HIREABLE

> A cybersecurity career, built as an arcade. 18 quests · 6 acts · one hireable portfolio.
> Push your work → GitHub Actions grades it → an arcade map levels you up.

Built for the SOC / Detection Engineering / DFIR / Pentest track. Every quest ships a **real GitHub artifact** and a **résumé bullet**, and each maps to a NIST CSF 2.0 function (Govern → Identify → Protect → Detect → Respond → Recover).

---

## 🎮 How the game works

1. **Pick a quest.** Open `quests/<id>/BRIEF.md` — it has the mission, objectives, how it's graded, and the loot.
2. **Do the work** in `quests/<id>/submission/`. Starter files are there to get you moving.
3. **Push to `main`.** The grader (`.github/workflows/grade.yml`) runs automatically:
   - `tfsec` on the cloud quest (needs 0 high/critical)
   - Sigma rule linting on detection quests
   - structure checks on reports/writeups
   - optional **Claude code review** that leaves feedback + awards XP
4. **The map levels up.** The grader writes `progress.json`; the arcade board in `docs/` reads it and ranks you up: `INITIATE → LAB RAT → SOC TIER 1 → DETECTION ENGINEER → INCIDENT RESPONDER → RED TEAMER → PURPLE OPERATOR → SUDO GOD`.
5. **Weekly nudge.** `.github/workflows/checkin.yml` opens an issue every Monday with your sitrep + next objective.

Can't auto-prove something (e.g. "install a hypervisor")? Drop an empty file named `.done` in that quest folder to self-attest.

## 🚀 Setup (≈5 min)

```bash
# 1. make it your repo
gh repo create operation-hireable --public --source=. --push
#    (or: create a repo on github.com and push this folder to it)

# 2. turn on the game board
#    Settings → Pages → Source: "Deploy from a branch" → branch: main, folder: /docs
#    your map lives at  https://<you>.github.io/operation-hireable/

# 3. (optional) turn on the AI reviewer
#    Settings → Secrets and variables → Actions → New secret
#    Name: ANTHROPIC_API_KEY   Value: <your key>
#    Without it, the deterministic checks still run — you just skip the written feedback.

# 4. run it once
#    Actions tab → "Grade Campaign" → Run workflow   (or just push a change)
```

## 🗺️ The campaign

| Act | Theme (NIST) | Quests |
|-----|--------------|--------|
| I · BOOT | Govern / Identify | Stand up the lab · portfolio hub · threat model |
| II · HARDEN | Protect | Secure Terraform · segmentation · **NIST CSF audit (boss)** |
| III · DETECT | Detect / SOC | Brute-force dashboard · Sigma-as-code · threat hunt |
| IV · RESPOND | Respond / DFIR | Mitnick case · 2nd investigation · IR runbook |
| V · ATTACK | Red / Pentest | Pentest report · web hunting · **AD purple loop (boss)** |
| VI · CAPSTONE | Recover / Ship | **PurpleLoop (boss)** · ship portfolio · **weaponize résumé (boss)** |

## 🧱 Meta-move

Building and running this grader pipeline is **itself a résumé project** — CI/CD that validates security artifacts with automated tooling + LLM review. That's Quest… well, that's a freebie. Put it on the résumé.

## 🔧 Honesty rule

Résumé bullets in each brief are **templates**. Swap in your real numbers and only claim what you actually did. Interviewers can smell inflation — accurate + specific beats impressive + vague every time.

---
*Grader: `scripts/grade.py` · Board: `docs/index.html` · Data: `campaign.json`*
