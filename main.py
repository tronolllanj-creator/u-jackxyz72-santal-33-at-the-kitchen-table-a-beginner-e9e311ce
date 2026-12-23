import os

TEXT = "Santal 33 Inspired Kitchen Batch\n100 gram batch\n- Sandalwood fragrance oil: 8.0 g\n- Iris accord: 2.5 g\n- Leather accord: 2.0 g\n- Ambrox oil: 2.0 g\n- Cedarwood oil: 1.5 g\n- Papyrus accord: 1.0 g\n- Violet fragrance oil: 0.8 g\n- Cardamom oil: 0.7 g\n- Perfumer's alcohol: 81.5 g\nTotal: 100.0 g\n1. Tare a clean glass jar on a kitchen scale. Pour in 81.5 g of perfumer's alcohol.\n2. Weigh in oils one at a time, stirring gently after each: sandalwood 8.0 g, iris 2.5 g, leather 2.0 g, ambrox 2.0 g, cedarwood 1.5 g, papyrus 1.0 g, violet 0.8 g.\n3. Add 0.7 g of cardamom oil last. Cap and shake gently to blend.\n4. Macerate sealed in a cool dark place for 14 days, shaking lightly every few days.\n5. Filter through a coffee filter into a dark spray bottle. Rest 2 more days.\nPatch test: Apply one drop to inner elbow, wait 24 hours. Stop if red or itchy. Keep from flame and eyes.\nThis recipe is inspired by the structure and clean, warm character of Santal 33."

# build content
content = (TEXT or '') + chr(10)

# validate length and non-empty
assert 1 <= len(content) <= 1000 and content.strip(), "bad content"

# resolve output dir
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
out_path = os.path.join(out_dir, "entry.txt")

# create directory when needed
os.makedirs(out_dir, exist_ok=True)

# write primary output (utf-8, text mode)
with open(out_path, "w", encoding="utf-8") as f:
    f.write(content)

# best-effort fallback write to /output/entry.txt when target is elsewhere
if os.path.abspath(out_dir) != "/output" and "/output/entry.txt" != os.path.abspath(out_path):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as g:
            g.write(content)
    except Exception:
        pass

# report
print(out_path)
print(len(content))
