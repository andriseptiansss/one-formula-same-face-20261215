from pathlib import Path

ENTRY = """Same face: copy-paste, don't rewrite
FACE, paste exact: Mina, 29, round face, chin-length black bob, blunt fringe, 2mm mole left cheek, thin scar right eyebrow, dark brown eyes, no lipstick, mustard cardigan over teal shirt.
STYLE+LIGHT, paste exact: matte gouache, cream paper, chunky black outlines, brush strokes showing, only #F2C14E, #1F4E5F, #E4572E, #FFF3D6. Warm light camera-left 45°, soft shadow right side of face, 3200K, no flash.
TEMPLATE: [FACE] + [doing ___ at ___] + [STYLE+LIGHT] --ar 4:5 --cref [front ref] --cw 75 --sref [style ref] --sw 200 --v 6.1
Don't reword it. I wrote 'short black hair' once, she came back 19 with a ponytail lol.
1 Mina buying tomatoes at a morning market, paper bag in both hands.
2 Mina under a rust-red umbrella at a rainy bus stop, wet shoes.
3 Mina fixing a rust radio at her kitchen table, screwdriver out.
CHECK at 200%: mole left, scar right brow, fringe same, shadow right, hands ok, no purple/pink? Two misses = bin it, reroll same prompt.
"""

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    out.write_text(text, encoding="utf-8")
    print(text, end="")

if __name__ == "__main__":
    main()
