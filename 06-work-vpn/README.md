# 06 - Work VPN profile

**Question:** The profile has a secret hidden inside.
**Flag:** `flare{st34l3r_l0gs_g0t_vpn_t00}`

## Solve
1. `VPN/OpenVPN/hartwell-lane.ovpn` is Peter McCallister's Hartwell & Lane client profile. `hartwell-lane.txt` next to it holds `pmccallister` / `Chicago1990!`.
2. The `<key>` block is PKCS#8 base64. Its tail is longer than a normal P-256 key, so decode it and look for text:
```
sed -n '/BEGIN PRIVATE/,/END PRIVATE/p' hartwell-lane.ovpn | grep -v -- ---- | tr -d '\r\n ' | base64 -d | strings
flare{st34l3r_l0gs_g0t_vpn_t00}
```
## Impact
Attacker gets username, password, client cert, key, CA and tls-crypt key. The company should revoke the cert (valid to Dec 2027) and rotate the password.
