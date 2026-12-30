# Q08 - Detection-as-Code  

**Act:** III DETECT | **NIST:** Detect | **XP:** 350 | **Est:** 4 hrs | **Difficulty:** Hard

## Mission
The real detection-engineering skill. Fire -> hunt -> write a rule -> document, for 8 ATT&CK techniques. The grader lints your Sigma rules and counts them.

## Objectives
- [ ] Install Atomic Red Team on the victim
- [ ] For 8 techniques: fire -> hunt -> write a Sigma rule
- [ ] Map every rule to a MITRE ATT&CK ID
- [ ] Document log source, logic, false positives
- [ ] Generate a MITRE Navigator layer

## How it's graded
At least **8** valid Sigma rules (`.yml` with title/logsource/detection) in `submission/`

_Can't auto-prove it? Drop an empty file named `.done` in this quest folder to self-attest._

## Loot
- **Artifact:** repo folder: quests/q8 - 8 Sigma rules + Navigator layer
- **Resume bullet:** Authored and tuned Sigma detections for 8 MITRE ATT&CK techniques with documented logic and false-positive guidance.
