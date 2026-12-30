#!/usr/bin/env python3
"""
OPERATION: HIREABLE - grader.
Walks every quest, runs its check, (optionally) asks Claude for qualitative
feedback, and writes progress.json (+ docs/progress.json for the game board).

Deterministic checks need no secrets. The Claude review step runs only if
ANTHROPIC_API_KEY is set, and never fails the build.
"""
import os, re, json, glob, subprocess, datetime, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAMP = json.load(open(os.path.join(ROOT, "campaign.json")))
MODEL = os.environ.get("CLAUDE_MODEL", "claude-haiku-5-5")
API_KEY = os.environ.get("ANTHROPIC_API_KEY", "").strip()

def qdir(qid):  return os.path.join(ROOT, "quests", qid)
def subdir(qid): return os.path.join(qdir(qid), "submission")

# ---------- deterministic checks ----------
def _glob_any(base, pattern):
    # pattern may hold alternatives separated by |
    for p in pattern.split("|"):
        if glob.glob(os.path.join(base, "**", p.strip()), recursive=True):
            return True
    return False

def check_files_present(qid, spec):
    base, missing = subdir(qid), []
    for pat in spec["patterns"]:
        if not _glob_any(base, pat): missing.append(pat)
    if missing:
        return False, "missing: " + ", ".join(missing)
    # reject untouched starter files
    for md in glob.glob(os.path.join(base, "**", "*.md"), recursive=True):
        if "_TODO" in open(md, encoding="utf-8", errors="ignore").read():
            return False, "still the starter file - add your real work"
    return True, "all required files present"

def check_markdown_sections(qid, spec):
    path = os.path.join(subdir(qid), spec["file"])
    if not os.path.exists(path): return False, f"{spec['file']} not found"
    text = open(path, encoding="utf-8", errors="ignore").read().lower()
    if "_todo:" in text or "todo: fill" in text:
        return False, "still contains TODO placeholders - fill it in"
    missing = [s for s in spec["sections"] if s.lower() not in text]
    ok = not missing
    return ok, ("all sections present" if ok else "missing sections: " + ", ".join(missing))

def check_sigma_lint(qid, spec):
    try:
        import yaml
    except Exception:
        return False, "PyYAML not installed"
    files = glob.glob(os.path.join(subdir(qid), "**", "*.yml"), recursive=True) + \
            glob.glob(os.path.join(subdir(qid), "**", "*.yaml"), recursive=True)
    valid = 0; bad = []
    for f in files:
        try:
            d = yaml.safe_load(open(f, encoding="utf-8"))
            if isinstance(d, dict) and all(k in d for k in ("title", "logsource", "detection")):
                valid += 1
            else:
                bad.append(os.path.basename(f))
        except Exception:
            bad.append(os.path.basename(f))
    need = spec.get("min", 1)
    ok = valid >= need
    msg = f"{valid}/{need} valid Sigma rules"
    if bad: msg += f" (invalid: {', '.join(bad[:4])})"
    return ok, msg

def check_terraform_tfsec(qid, spec):
    base = subdir(qid)
    if not glob.glob(os.path.join(base, "**", "*.tf"), recursive=True):
        return False, "no .tf files found"
    try:
        r = subprocess.run(["tfsec", base, "--format", "json", "--soft-fail"],
                           capture_output=True, text=True, timeout=180)
        data = json.loads(r.stdout or "{}")
        results = data.get("results") or []
        sev = [x for x in results if (x.get("severity") or "").upper() in ("HIGH", "CRITICAL")]
        ok = len(sev) == 0
        return ok, (f"tfsec clean ({len(results)} low/medium notes)" if ok
                    else f"{len(sev)} high/critical finding(s) - fix them")
    except FileNotFoundError:
        return False, "tfsec not installed on this runner"
    except Exception as e:
        return False, f"tfsec error: {e}"

CHECKS = {"files_present": check_files_present, "markdown_sections": check_markdown_sections,
          "sigma_lint": check_sigma_lint, "terraform_tfsec": check_terraform_tfsec}

# ---------- optional Claude review ----------
def claude_review(q):
    if not API_KEY: return ""
    # gather submission text (truncated)
    chunks = []
    for f in sorted(glob.glob(os.path.join(subdir(q["id"]), "**", "*"), recursive=True)):
        if os.path.isfile(f) and os.path.getsize(f) < 60000 and \
           f.rsplit(".",1)[-1] in ("md","tf","yml","yaml","txt","py","json"):
            chunks.append(f"### {os.path.relpath(f, subdir(q['id']))}\n" +
                          open(f, encoding="utf-8", errors="ignore").read()[:8000])
    if not chunks: return ""
    prompt = (f"You are a senior security hiring manager reviewing a candidate's portfolio "
              f"submission for the quest '{q['name']}': {q['brief']}\n\n"
              f"Submission:\n\n" + "\n\n".join(chunks)[:40000] +
              "\n\nGive 2-4 sentences of blunt, specific feedback: what's strong, what a real "
              "interviewer would poke holes in, and one concrete improvement. No fluff.")
    body = json.dumps({"model": MODEL, "max_tokens": 400,
                       "messages": [{"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=body,
        headers={"x-api-key": API_KEY, "anthropic-version": "2023-06-01",
                 "content-type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            out = json.load(r)
        return "".join(b.get("text","") for b in out.get("content", [])).strip()
    except Exception as e:
        return f"(review skipped: {e})"

# ---------- totals (must match the game board) ----------
RANKS = CAMP["ranks"]
def rank_for(frac):
    r = RANKS[0]
    for x in RANKS:
        if frac >= x["at"]: r = x
    return r["name"]

def main():
    prog_path = os.path.join(ROOT, "progress.json")
    prog = json.load(open(prog_path)) if os.path.exists(prog_path) else {"quests": {}}
    total_xp = sum(q["xp"] for a in CAMP["acts"] for q in a["quests"])
    earned = 0; lines = []
    for a in CAMP["acts"]:
        for q in a["quests"]:
            qid = q["id"]
            selfdone = os.path.exists(os.path.join(qdir(qid), ".done"))
            if selfdone:
                ok, msg = True, "self-attested (.done present)"
            else:
                fn = CHECKS.get(q["check"]["type"])
                ok, msg = fn(qid, q["check"]) if fn else (False, "unknown check")
            fb = claude_review(q) if ok and q.get("review") else ""
            xp = q["xp"] if ok else 0
            earned += xp
            prog["quests"][qid] = {"done": ok, "xp_awarded": xp,
                "status": "complete" if ok else "in_progress",
                "checks": [msg], "feedback": fb,
                "graded_at": datetime.datetime.now(datetime.timezone.utc).isoformat()}
            lines.append(f"{'✅' if ok else '⬜'} {qid.upper():4} {q['name'][:28]:28} {('+'+str(xp)+' XP') if ok else msg}")
    frac = earned / total_xp if total_xp else 0
    prog["totals"] = {"xp": earned, "total_xp": total_xp, "pct": round(frac*100),
                      "level": 1 + int(49*frac), "rank": rank_for(frac)}
    prog["updated_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    json.dump(prog, open(prog_path, "w"), indent=2)
    docs = os.path.join(ROOT, "docs"); os.makedirs(docs, exist_ok=True)
    json.dump(prog, open(os.path.join(docs, "progress.json"), "w"), indent=2)

    report = (f"# OPERATION: HIREABLE - grade report\n\n"
              f"**Rank:** {prog['totals']['rank']} · **LVL {prog['totals']['level']}** · "
              f"**{earned}/{total_xp} XP ({prog['totals']['pct']}%)**\n\n```\n" +
              "\n".join(lines) + "\n```\n")
    print(report)
    summ = os.environ.get("GITHUB_STEP_SUMMARY")
    if summ:
        with open(summ, "a") as f: f.write(report)

if __name__ == "__main__":
    main()
