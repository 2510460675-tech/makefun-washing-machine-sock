import os

LINE = "I kept the blue sock on purpose: you cram me past the line every Sunday, so consider it rent for the spin cycle you call 'gentle'."

print(LINE)
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "output.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
except OSError:
    pass
