# 02 - Pizza account

**Question:** Username and password of the family's account at Kevin's go-to pizza place.
**Flag:** `kate.mccallister@outlook.com/flare{Lincoln671!}`

## Solve
1. `Clipboard.txt` has Kevin's order: "Little Nero's: 1 large cheese, 1 large pepperoni".
2. `Chrome/Profile 4/History.txt` shows `littlenerospizza.com/order/menu`.
3. Search saved passwords for the site:
```
grep -rh -B3 -A3 littlenerospizza Chrome/*/Passwords.txt
```
`Chrome/Default/Passwords.txt` (Kate's profile):
```
URL: https://www.littlenerospizza.com/account/login
USER: kate.mccallister@outlook.com
PASS: flare{Lincoln671!}
```
No other pizza sites appear in the log.
