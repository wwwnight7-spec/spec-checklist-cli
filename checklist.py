import sys

def summarize(lines):
      done = sum(1 for l in lines if l.startswith("[x]"))
      total = sum(1 for l in lines if l.startswith("[x]") or l.startswith("[ ]"))
      return done, total

if __name__ == "__main__":
      lines = sys.stdin.read().splitlines()
      d, t = summarize(lines)
      pct = int(100 * d / t) if t else 0
      print(f"{d}/{t} done ({pct}%)")
