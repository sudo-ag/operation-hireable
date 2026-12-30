# Q07 - Catch the Brute Force  

**Act:** III DETECT | **NIST:** Detect | **XP:** 300 | **Est:** 2-3 hrs | **Difficulty:** Medium

## Mission
The signature shot: failed logins spike, alert fires. Generate the attack, build the dashboard + alert, prove it with a screenshot.

## Objectives
- [ ] Brute-force the victim from Kali (hydra/crowbar)
- [ ] Find failed-logon events (Windows 4625)
- [ ] Dashboard: failed logins over time + source IPs
- [ ] Alert on threshold + novel source IP
- [ ] Validate by re-running the attack

## How it's graded
Submission folder contains: `README.md`, `*.png|*.jpg|*.jpeg|*.gif`

_Can't auto-prove it? Drop an empty file named `.done` in this quest folder to self-attest._

## Loot
- **Artifact:** repo folder: quests/q7 - dashboard screenshot + saved search
- **Resume bullet:** Built a SIEM dashboard and alert detecting brute-force authentication, validated against simulated attacks.
