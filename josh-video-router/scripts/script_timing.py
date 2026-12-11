#!/usr/bin/env python3
"""script_timing: estimate how long each script.txt line takes to say, before any voiceover credit is spent.

Usage:
  python3 script_timing.py script.txt                              # estimate with the default speaking rates
  python3 script_timing.py script.txt --calibrate old/timing.json  # scale the rates to a real voiceover first
  python3 script_timing.py en/script.txt --target 90               # also compare the total with a target length

script.txt is the router's format: one line per shot, "[1] 文字" or plain text, blank lines skipped.
Chinese, English and mixed lines are all fine: Chinese is counted by character, English by word.
timing.json is stock-footage-reel/scripts/align.py output from an earlier video in the same voice; its
speech_start / speech_end per line give the real pace, so the estimate stops relying on the default rates.

Checks (ERROR exits 1, WARN needs a look):
  ERROR  total over --max-total (default 180 s: house rule, under 3 minutes)
  WARN   hook over --hook-max (default 3 s): line 1 up to its first pause; the first seconds decide who stays
  WARN   a line over --line-max (default 9 s): split it or change the picture inside it
  WARN   a line under --line-min (default 2 s): a shot that short is hard to cut footage for
  INFO   characters sent to TTS (what ElevenLabs bills) and the total against --target

Estimates, not measurements. Default rates (zh 4.5 characters/s, en 2.6 words/s) are starting points, not
measured on Josh's voice: calibrate with a timing.json as soon as one exists. Numbers in the text are counted
by digit, punctuation adds a short pause. A line with no speakable text counts as 0 s.
"""
import argparse, json, re, sys
from pathlib import Path

CJK = re.compile(r"[㐀-鿿豈-﫿]")
WORD = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)*")
DIGITS = re.compile(r"\d+")
SHORT_PAUSE = set("，、；：,;:")
LONG_PAUSE = set("。？！.?!…")


def read_script(path):
    lines = []
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if s:
            lines.append(re.sub(r"^\[\d+\]\s*", "", s))
    return lines


def units(text):
    """(cjk_chars, latin_words, digits, short_pauses, long_pauses) for one line."""
    no_digits = DIGITS.sub(" ", text)
    return (len(CJK.findall(no_digits)), len(WORD.findall(no_digits)), sum(len(d) for d in DIGITS.findall(text)),
            sum(text.count(c) for c in SHORT_PAUSE), sum(text.count(c) for c in LONG_PAUSE.difference(".")) +
            len(re.findall(r"\.(?=\s|$)", text)))


def estimate(text, zh_rate, en_rate, short_pause, long_pause):
    cjk, words, digits, sp, lp = units(text)
    # a digit is read as about one syllable in either language
    speech = cjk / zh_rate + words / en_rate + digits / zh_rate
    if speech == 0:
        return 0.0
    # the last punctuation mark of a line is the gap between shots, which the cut absorbs
    if text and (text[-1] in LONG_PAUSE or text[-1] in SHORT_PAUSE):
        sp, lp = (sp - 1, lp) if text[-1] in SHORT_PAUSE else (sp, max(0, lp - 1))
    return speech + max(0, sp) * short_pause + lp * long_pause


def calibrate(timing_path, zh_rate, en_rate, short_pause, long_pause):
    """Scale factor = real speech time / estimated time over all lines of an earlier voiceover."""
    data = json.loads(Path(timing_path).read_text(encoding="utf-8"))
    real = est = 0.0
    for ln in data.get("lines", []):
        if "speech_start" in ln and "speech_end" in ln:
            e = estimate(ln.get("text", ""), zh_rate, en_rate, short_pause, long_pause)
            if e > 0:
                real += ln["speech_end"] - ln["speech_start"]
                est += e
    if est == 0:
        sys.exit(f"{timing_path}: no lines with speech_start / speech_end to calibrate from")
    return real / est, data.get("method", "")


def tc(sec):
    return f"{int(sec // 60)}:{sec % 60:04.1f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("--zh-rate", type=float, default=4.5, help="Chinese characters per second (default 4.5)")
    ap.add_argument("--en-rate", type=float, default=2.6, help="English words per second (default 2.6, ~156 wpm)")
    ap.add_argument("--short-pause", type=float, default=0.15, help="seconds per ，、；： inside a line")
    ap.add_argument("--long-pause", type=float, default=0.35, help="seconds per 。？！ inside a line")
    ap.add_argument("--calibrate", metavar="TIMING_JSON", help="align.py timing.json from an earlier video, same voice")
    ap.add_argument("--hook-max", type=float, default=3.0)
    ap.add_argument("--line-max", type=float, default=9.0)
    ap.add_argument("--line-min", type=float, default=2.0)
    ap.add_argument("--max-total", type=float, default=180.0)
    ap.add_argument("--target", type=float, help="intended total length in seconds")
    ap.add_argument("--json", help="also write the per-line estimates here")
    a = ap.parse_args()

    lines = read_script(a.script)
    if not lines:
        sys.exit(f"{a.script}: no lines")
    scale, note = 1.0, f"default rates (zh {a.zh_rate}/s, en {a.en_rate} words/s), not calibrated"
    if a.calibrate:
        scale, method = calibrate(a.calibrate, a.zh_rate, a.en_rate, a.short_pause, a.long_pause)
        note = f"calibrated x{scale:.2f} from {a.calibrate}" + (f" ({method})" if method else "")

    rows, t, issues = [], 0.0, []
    for i, text in enumerate(lines, 1):
        sec = round(estimate(text, a.zh_rate, a.en_rate, a.short_pause, a.long_pause) * scale, 1)
        flags = []
        if i == 1:
            hook = re.split(r"[，、；：,;:。？！?!]", text, maxsplit=1)[0]
            hook_sec = round(estimate(hook, a.zh_rate, a.en_rate, a.short_pause, a.long_pause) * scale, 1)
            if hook_sec > a.hook_max:
                flags.append(f"hook (first clause) {hook_sec:.1f}s > {a.hook_max:g}s: put the point before the first pause")
        if sec > a.line_max:
            flags.append(f"long > {a.line_max:g}s: split it or change the picture inside it")
        elif 0 < sec < a.line_min:
            flags.append(f"short < {a.line_min:g}s")
        rows.append({"i": i, "start": round(t, 2), "sec": sec, "chars": len(text), "text": text, "flags": flags})
        issues += [("WARN", f"line {i}: {f}") for f in flags]
        t += sec

    print(f"SCRIPT TIMING  {a.script}  ({note})")
    for r in rows:
        mark = "  <- " + "; ".join(r["flags"]) if r["flags"] else ""
        print(f"  [{r['i']:>2}] {tc(r['start']):>6}  {r['sec']:4.1f}s  {r['text'][:28]}{mark}")
    total_chars = sum(r["chars"] for r in rows)
    print(f"  total ~{tc(t)} ({t:.0f}s) over {len(rows)} lines; {total_chars} characters sent to TTS")
    if t > a.max_total:
        issues.append(("ERROR", f"total ~{t:.0f}s is over {a.max_total:g}s (house rule: under 3 minutes); "
                                "split into two videos or drop minor lines, never speed up the voice"))
    if a.target:
        diff = t - a.target
        issues.append(("INFO", f"{abs(diff):.0f}s {'over' if diff > 0 else 'under'} the {a.target:g}s target"))
    for level, msg in issues:
        print(f"  {level:5} {msg}")
    if a.json:
        Path(a.json).write_text(json.dumps({"note": note, "total": round(t, 2), "lines": rows},
                                           ensure_ascii=False, indent=2), encoding="utf-8")
    sys.exit(1 if any(lv == "ERROR" for lv, _ in issues) else 0)


if __name__ == "__main__":
    main()
