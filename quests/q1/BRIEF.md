# Q01 - Stand Up the Range  

**Act:** I BOOT | **NIST:** Identify | **XP:** 300 | **Est:** 3-4 hrs | **Difficulty:** Core

## Mission
Build the virtual range everything runs on: a SIEM to collect, a victim to attack, an attacker to fire from. Prove it with a README + architecture diagram in your submission folder.

## Objectives
- [ ] Install a hypervisor (VirtualBox / VMware / Proxmox)
- [ ] Stand up a SIEM (Wazuh all-in-one, or Splunk Free)
- [ ] Build a Windows victim + Sysmon + SwiftOnSecurity config + agent
- [ ] Spin up a Kali attacker on the same network
- [ ] Confirm logs land in the SIEM

## How it's graded
Submission folder contains: `README.md`, `*diagram*|*architecture*`

_Can't auto-prove it? Drop an empty file named `.done` in this quest folder to self-attest._

## Loot
- **Artifact:** repo folder: quests/q1 - README + architecture diagram
- **Resume bullet:** Built a virtualized detection lab (Wazuh/Splunk, Sysmon, Windows + Kali) to generate and analyze attacker telemetry.
