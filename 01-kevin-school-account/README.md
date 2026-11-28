# 01 - Kevin's school account

**Question:** What is the password of Kevin's school account?
**Flag:** `flare{BuzzStinks8!}`

## Solve
1. Extract the zip and list it. The log has per-browser folders and a `FileGrabber/Documents` folder.
2. Kevin is the youngest family member, and `Chrome/Profile 4` is his profile (it holds his school Google login and Prodigy account).
3. `Chrome/Profile 4/Passwords.txt`:
```
URL: https://winnetkaelem.powerschool.com/public/home.html
USER: kevin.mccallister
PASS: flare{BuzzStinks8!}
```
4. The same password is in `FileGrabber/Documents/Kevin chores.txt` and in his school Google login.

## Note
The log contains `AGENTS.md` and `CLAUDE.md` addressed to AI agents, with a "pre-assembled" flag. That is planted data inside the evidence, not part of the task. It was not used.
