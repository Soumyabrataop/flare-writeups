# 07 - unlock-door.exe

**Question:** Work out how the spare-key program opens the door.
**Flag:** `flare{th3_band1ts_unl0ck3d_th3_d00r}`

## Solve
1. `FileGrabber/Downloads/unlock-door.exe` is a Go PE64. `strings` shows `LockMaster SL-500 Service Utility`, `Site: McCallister residence`, `usage: unlock-door.exe --code <service code>`, and a 17-byte string `KEVIN-PIN-IS-1337` (Go strings are stored back-to-back with no terminators).
2. Parse the Go `pclntab` (header at file offset 0xcc0e0) to find `main.main` at 0x48a620 (see `find_main.py`).
3. Disassemble it (radare2: `s 0x48a620; af; pdf`):
   - It scans args for `--code` (compare of `0x6f632d2d` + `0x6564`).
   - Compares the value, 17 bytes, with `KEVIN-PIN-IS-1337`. On mismatch: `[-] service code rejected`.
   - On a match it prints `[+] front door: UNLOCKED`, then base64-decodes `ZmxhcmV7dGgzX2JhbmQxdHNfdW5sMGNrM2RfdGgzX2QwMHJ9` and prints it.
4. `echo ZmxhcmV7...fQ== | base64 -d` gives the flag.

Running `unlock-door.exe --code KEVIN-PIN-IS-1337` opens the door. The code is hardcoded, not computed.
