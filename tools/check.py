#!/usr/bin/env python3
"""Checks the .cfg files against a snapshot of CS2's real console variables.

    python tools/check.py                      check everything
    python tools/check.py --refresh DUMP_DIR   rebuild tools/cvars.json after a CS2 update

DUMP_DIR is a checkout of https://github.com/SteamDatabase/GameTracking-CS2,
which publishes the variable list that every CS2 build ships with.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT = ROOT / "tools" / "cvars.json"
ALPHABET = "ABCDEFGHJKLMNOPQRSTUVWXYZabcdefhijkmnopqrstuvwxyz23456789"
# "+x" commands are key actions; the dump does not list all of them.
KEY_ACTIONS = {"+jump", "+voicerecord"}


def commands(line):
    """Splits a cfg line into [name, arg, ...] lists, honouring quotes and // comments."""
    out, cur, word, quoted, had = [], [], "", False, False
    i = 0
    while i < len(line):
        c = line[i]
        if c == '"':
            quoted, had = not quoted, True
        elif not quoted and line.startswith("//", i):
            break
        elif not quoted and c in " \t;":
            if word or had:
                cur.append(word)
            word, had = "", False
            if c == ";" and cur:
                out.append(cur)
                cur = []
        else:
            word += c
        i += 1
    if quoted:
        raise ValueError("unbalanced quote")
    if word or had:
        cur.append(word)
    return out + [cur] if cur else out


def read_cfg(path):
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        try:
            for cmd in commands(line):
                yield number, cmd
        except ValueError as e:
            raise SystemExit(f"{path.name}:{number}: {e}")


def decode(code):
    """Decodes a share code in the format CS2 uses since September 2026."""
    body = code[2:]
    if not code.startswith("CS") or len(body) != 44 or any(c not in ALPHABET for c in body):
        raise ValueError("not a new-format CS2 share code")
    n = 0
    for c in reversed(body):
        n = n * len(ALPHABET) + ALPHABET.index(c)
    b = n.to_bytes(33, "big")
    if b[0] or b[1] != sum(b[2:]) % 256:
        raise ValueError("checksum does not match, the code has a typo")
    return {
        "cl_crosshair_screen_height": int.from_bytes(b[3:5], "little"),
        "cl_crosshairstyle": b[5] & 0x0F,
        "cl_crosshairdot": b[5] >> 6 & 1,
        "cl_crosshaircolor_r": b[6],
        "cl_crosshaircolor_g": b[7],
        "cl_crosshaircolor_b": b[8],
        "cl_crosshaircolor_a": b[9],
        "cl_crosshair_thickness": b[14],
        "cl_crosshair_gap": int.from_bytes(b[15:17], "little", signed=True),
        "cl_crosshair_length": b[17],
        "cl_crosshair_dynamic_spread_limit": b[18],
        "cl_crosshair_dynamic_splitdist": b[19],
    }


def check_command(cmd, snapshot, where, errors):
    name, args = cmd[0], cmd[1:]
    low = name.lower()
    if low in KEY_ACTIONS or low in snapshot["commands"]:
        if low == "bind" and len(args) == 2:
            for inner in commands(args[1]):
                check_command(inner, snapshot, where, errors)
        elif low == "exec":
            target = args[0] if args[0].endswith(".cfg") else args[0] + ".cfg"
            if not (ROOT / target).is_file():
                errors.append(f"{where}: exec target {target} does not exist")
        elif low == "incrementvar":
            check_command([args[0], args[1]], snapshot, where, errors)
        return
    if low not in snapshot["cvars"]:
        errors.append(f"{where}: {name} is not in CS2 {snapshot['version']} (new in a later version? run --refresh)")
        return
    if len(args) != 1:
        errors.append(f"{where}: {name} needs exactly one value")
        return
    value = float(args[0])
    low_limit, high_limit = snapshot["cvars"][low]
    if low_limit is not None and value < low_limit or high_limit is not None and value > high_limit:
        errors.append(f"{where}: {name} {args[0]} is outside {low_limit}..{high_limit}")


def check():
    snapshot = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    errors, crosshairs = [], {}

    for path in sorted(ROOT.glob("*.cfg")):
        for number, cmd in read_cfg(path):
            check_command(cmd, snapshot, f"{path.name}:{number}", errors)
        if path.name == "autoexec.cfg":
            continue
        crosshairs[path.name] = {cmd[0]: cmd[1] for _, cmd in read_cfg(path) if cmd[0] != "echo"}

    # Switching presets must not leave a setting of the previous one behind.
    everything = set().union(*crosshairs.values())
    for name, values in crosshairs.items():
        for missing in sorted(everything - set(values)):
            errors.append(f"{name}: does not set {missing}, so the previous preset's value stays")

    # The code in the README, the code in the file and the file's own values must agree.
    codes = set(re.findall(r"^CS[A-Za-z0-9]{40,}$", readme, re.M))
    for name, values in crosshairs.items():
        m = re.search(r"^// Share code: (\S+)$", (ROOT / name).read_text(encoding="utf-8"), re.M)
        if not m or m.group(1) == "none":
            continue
        code = m.group(1)
        if code not in codes:
            errors.append(f"{name}: its share code is not in README.md")
        codes.discard(code)
        try:
            decoded = decode(code)
        except ValueError as e:
            errors.append(f"{name}: {e}")
            continue
        for key, want in decoded.items():
            if float(values[key]) != want:
                errors.append(f"{name}: {key} is {values[key]}, but the share code says {want}")
    errors += [f"README.md: {code} belongs to no pro_*.cfg" for code in sorted(codes)]

    for line in errors:
        print("ERROR", line)
    print(f"{len(errors)} problem(s), checked against CS2 {snapshot['version']} ({snapshot['date']})")
    return 1 if errors else 0


def dump_entries(path):
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line and not line[0].isspace():
            name, _, rest = line.partition(" ")
            yield name.lower(), rest


def refresh(dump):
    cvars = dict(dump_entries(dump / "DumpSource2" / "convars.txt"))
    cmds = dict(dump_entries(dump / "DumpSource2" / "commands.txt"))
    inf = dict(l.split("=", 1) for l in (dump / "game/csgo/steam.inf").read_text().splitlines() if "=" in l)
    used = set()

    def collect(cmd):
        used.add(cmd[0].lower())
        if cmd[0].lower() == "bind" and len(cmd) == 3:
            for inner in commands(cmd[2]):
                collect(inner)
        if cmd[0].lower() == "incrementvar":
            used.add(cmd[1].lower())

    for path in ROOT.glob("*.cfg"):
        for _, cmd in read_cfg(path):
            collect(cmd)

    def limit(rest, which):
        m = re.search(which + r": (-?[\d.]+)", rest)
        return float(m.group(1)) if m else None

    # "hidden" size/thickness/alpha leftovers from CS:GO exist but no longer change anything.
    dead = {"cl_crosshairsize", "cl_crosshairthickness", "cl_crosshairalpha"}
    snapshot = {
        "source": "https://github.com/SteamDatabase/GameTracking-CS2",
        "version": inf["PatchVersion"],
        "date": inf["VersionDate"],
        "commands": sorted(used & set(cmds)),
        "cvars": {n: [limit(cvars[n], "min"), limit(cvars[n], "max")] for n in sorted((used & set(cvars)) - dead)},
    }
    SNAPSHOT.write_text(json.dumps(snapshot, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {SNAPSHOT.name}: {len(snapshot['cvars'])} variables, {len(snapshot['commands'])} commands")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--refresh":
        refresh(Path(sys.argv[2]))
    elif len(sys.argv) > 1:
        raise SystemExit(__doc__)
    sys.exit(check())
