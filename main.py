import os
import sys

TEXT = "Matcha: 4 g\nWater: 60 g\nMilk: 150 g\nSweetener: 10 g\nIce: 100 g\nSift ceremonial matcha into bowl, add 60 g water at 80 C, whisk briskly 30 s in W motion until thick foam forms. Dissolve sweetener completely. Fill tall glass with ice, pour cold milk, then gently layer matcha over back of spoon. Stir well before drinking.\nTip: 1:15 matcha-to-water ratio prevents clumps and yields perfectly silky smooth texture."

def main():
    content = TEXT + "\n"
    if not (1 <= len(content) <= 500 and content.strip()):
        raise ValueError("content validation failed")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = out_dir + os.sep + "entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    print(f"{out_path} {len(content)}")

if __name__ == "__main__":
    main()
