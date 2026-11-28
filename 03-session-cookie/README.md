# 03 - Session cookie

**Question:** Find Kevin's store session cookie and see what it reveals.
**Flag:** `flare{jwt_t0_k3v1ns_t0ys}`

## Solve
1. `Chrome/Profile 4/History.txt` shows Kevin's wishlist at `duncanstoychest.com/account/wishlist`.
2. `Cookies/` has a `dtc_session` cookie for `.duncanstoychest.com`. It has three dot-separated base64url parts, so it is a JWT.
3. Decode the payload (middle part):
```
echo <payload> | base64 -d
{"sub":"kmccallister08","name":"Kevin McCallister","email":"kevin.mccallister@students.winnetkaelem.org","tier":"Gold Kid","wishlist":["Talkboy","Micro Machines"],"flag":"flare{jwt_t0_k3v1ns_t0ys}","iat":1760800000}
```
## Impact
JWT payloads are only encoded, not encrypted. The cookie leaks identity data, and replaying it hijacks the session without the password.
