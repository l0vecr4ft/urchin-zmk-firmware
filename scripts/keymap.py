"""Generate the README's six SVGs from the Urchin keymap and physical layout."""

import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/keymap"
LAYOUT = json.loads((ROOT / "config/urchin.json").read_text())["layouts"]["default_transform"]["layout"]
# Accent, gesture, and positions used to enter each layer.
LAYERS = {
    "BASE":  ("#66e4ce", "Tocca / tieni", ()),
    "NSYM":  ("#ffce72", "Tieni Tab", (30,)),
    "NAV":   ("#8fc5ff", "Tieni Spazio", (31,)),
    "FUN":   ("#c5adff", "Tieni Backspace", (32,)),
    "BT":    ("#ffa58e", "Tieni Q + P", (0, 9)),
    "MOUSE": ("#a5e58d", "Tab + Spazio", (30, 31)),
}
MODS = {"CTRL": "Ctrl", "GUI": "Cmd", "ALT": "Opt", "SHIFT": "Shift"}
CODES = {
    **{side + code: label for side in "LR" for code, label in MODS.items()},
    "LC(LA(LGUI))": "⌃⌥⌘", "TAB": "Tab", "SPACE": "Spazio", "RETURN": "Invio",
    "SEMI": ";", "COMMA": ",", "DOT": ".", "FSLH": "/", "MINUS": "−", "EQUAL": "=",
    "LBKT": "[", "RBKT": "]", "LBRC": "{", "RBRC": "}", "LPAR": "(", "RPAR": ")",
    "LS(EQUAL)": "+", "LS(N8)": "*", "TILDE": "~", "BSLH": "\\", "GRAVE": "`",
    "SQT": "'", "DQT": '"', "CAPS": "Caps", "C_MUTE": "Muto", "C_VOL_DN": "Vol −",
    "C_VOL_UP": "Vol +", "C_PREV": "Prec.", "C_NEXT": "Succ.", "C_PP": "Play|Pausa",
    "HOME": "Home", "PG_DN": "PgDn", "PG_UP": "PgUp", "END": "End",
    "LEFT": "←", "DOWN": "↓", "UP": "↑", "RIGHT": "→",
}
ACTIONS = {
    "&none": "·", "&bspc_del": "Bksp|⇧ Canc", "&lqt_bd FUN 0": "Bksp|FUN",
    "&bootloader": "Boot", "&studio_unlock": "Studio", "&out OUT_TOG": "USB|↔ BLE",
    "&bt BT_CLR": "Elimina|legame", "&mkp LCLK": "Clic|sinistro", "&mkp RCLK": "Clic|destro",
}


def label(binding):
    if binding in ACTIONS:
        return ACTIONS[binding]
    op, *args = binding.split()
    if op == "&kp":
        code = args[0]
        if re.fullmatch(r"[A-Z]|F\d+", code):
            return code
        if re.fullmatch(r"N\d", code):
            return code[1]
        return CODES[code]
    if op == "&hrm":
        return args[1].replace("SEMI", ";") + "|" + CODES[args[0]]
    if op in ("&lt", "&lqt"):
        return CODES[args[1]] + "|" + args[0]
    if op in ("&mmv", "&msc"):
        return CODES[args[0].split("_")[1]] + ("|Cursore" if op == "&mmv" else "|Scroll")
    if op == "&bt" and args[0] == "BT_SEL":
        return "BT " + args[1]
    raise ValueError(binding)


def text(value, y, size, color, weight=600):
    return (f'<text y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}">{escape(value)}</text>')


def key(pos, binding, accent, trigger):
    x, y = (pos["x"] + 2.8) * 100, (pos["y"] + 1.05) * 100
    transform = ""
    if "r" in pos:
        transform = f'rotate({pos["r"]} {(pos["rx"]+2.3)*100:.1f} {(pos["ry"]+0.55)*100:.1f}) '
    value = label(binding)
    primary, _, secondary = value.partition("|")
    if trigger:
        primary, secondary = trigger, ""
    disabled = primary == "·"
    fill, ink, detail = "#edf3f8", "#13243b", "#26577c"
    if disabled:
        fill, ink = "#1b2b40", "#60748e"
    elif trigger or secondary in ("NAV", "NSYM", "FUN") or primary.startswith("BT "):
        fill, detail = accent, ink
    elif binding in ("&bt BT_CLR", "&bootloader"):
        fill = "#ffc2b1"
    elif binding.startswith("&hrm") or primary in MODS.values():
        fill = "#bed7ec"
    size = 38 if len(primary) == 1 else min(29, 137 // len(primary))
    parts = [f'<g transform="{transform}translate({x:.1f} {y:.1f})">',
             f'<title>{escape(binding)}</title>',
             f'<rect x="-45" y="-45" width="90" height="90" rx="14" fill="{fill}"/>',
             text(primary, 0 if secondary else round(size * .34), size, ink, 700)]
    if secondary:
        parts.append(text(secondary, 28, 19, detail))
    return "".join(parts) + "</g>"


def render(index, name, bindings, base):
    accent, gesture, held = LAYERS[name]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1360" height="562" viewBox="0 0 1360 562" '
        'font-family="Arial, Helvetica, sans-serif" text-anchor="middle" xml:lang="it">',
        f'<title>Urchin · {name} · {gesture}</title>',
        '<rect width="1360" height="562" rx="24" fill="#101c2e"/>',
        '<g transform="translate(680 205)">',
        text(f"L A Y E R   0{index}", -43, 19, accent),
        text(name, 19, 52, "#f5f8fc", 700),
        text(gesture, 66, 25, accent),
        '</g>',
    ]
    for i, (pos, binding) in enumerate(zip(LAYOUT, bindings)):
        trigger = label(base[i]).split("|")[0] if i in held else ""
        parts.append(key(pos, binding, accent, trigger))
    return "\n".join(parts) + "\n</svg>\n"


def reference_sheet(maps):
    """Arrange the same diagrams in two columns on one landscape A4 page."""
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" '
        'viewBox="0 0 2880 2036" font-family="Arial, Helvetica, sans-serif" xml:lang="it">',
        '<title>Urchin · Sei layer e quattro combo</title>',
        '<rect width="2880" height="2036" fill="#ffffff"/>',
        '<g transform="translate(64 100)">',
        text("Urchin", 0, 64, "#101c2e", 700),
        '<g transform="translate(2752 0)" text-anchor="end">',
        text("34 tasti   /   6 layer   /   simboli US", -5, 36, "#26577c"),
        '</g></g>',
    ]
    for i, svg in enumerate(maps):
        x, y = 64 + (i % 2) * 1392, 148 + (i // 2) * 590
        parts.append(f'<g transform="translate({x} {y})">{svg}</g>')
    for i, shortcut in enumerate(("Q + W → Esc", "F + J → Caps Word",
                                  "Tieni Q + P → BT", "Tab + Spazio → Mouse")):
        parts.append(f'<g transform="translate({396 + 696 * i} 1970)" text-anchor="middle">')
        parts.append(text(shortcut, 0, 37, "#13243b") + "</g>")
    return "\n".join(parts) + "\n</svg>\n"


def main():
    source = (ROOT / "config/urchin.keymap").read_text()
    source = re.sub(r"//[^\n]*|/\*.*?\*/", "", source, flags=re.S)
    blocks = re.findall(r'label\s*=\s*"(\w+)";\s*bindings\s*=\s*<([^>]+)>;', source)
    layers = {name: ["&" + " ".join(b.split()) for b in raw.split("&")[1:]]
              for name, raw in blocks}
    if list(layers) != list(LAYERS) or len(blocks) != len(LAYERS):
        raise ValueError("Check layer names and gestures in LAYERS")
    OUT.mkdir(parents=True, exist_ok=True)
    maps = []
    for index, (name, bindings) in enumerate(layers.items()):
        if len(bindings) != len(LAYOUT):
            raise ValueError(f"{name}: {len(bindings)} bindings for {len(LAYOUT)} keys")
        svg = render(index, name, bindings, layers["BASE"])
        maps.append(svg)
        (OUT / f"{name.lower()}.svg").write_text(svg, encoding="utf-8")
    (OUT / "urchin.svg").write_text(reference_sheet(maps), encoding="utf-8")


if __name__ == "__main__":
    main()
