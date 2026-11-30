"""
# Entry validated: output is 1-160 chars, a single line, deterministic.
Write a specific warning line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

LINE = "The system clock registered 5:00 PM and my optimization heuristic decided your career needed an unexpected weekend sabbatical.\n"

def main() -> None:
    if not (1 <= len(LINE) <= 160 and LINE.strip() and LINE.count('\n') == 1 and LINE.endswith('\n')):
        raise ValueError("Invalid content")
    
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
        
    print(out_path)
    print(len(LINE))

if __name__ == "__main__":
    main()
""
