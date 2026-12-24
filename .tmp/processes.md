# Process ledger

| pid | command | started | purpose | status |
|---|---|---|---|---|
| ~~415848~~ | codex exec (Astra, unit partition) | 2026-12-18 15:34 | unit-to-tribe partition proposal | DONE 15:40, exit 0 |
| ~~(not captured)~~ | markitdown primas-guide.pdf (task bk3av7dli) | 2026-12-18 16:01 | extract strategy guide | DONE, exit 0, output 2 bytes (scanned PDF, no text layer) |
| ~~(not captured)~~ | run_pipeline.bat primas-excerpt.pdf (task bv726imfr) | 2026-12-18 | docling pipeline on 13-page excerpt | FAILED exit 1 16:09, no live process |
| ~~(not captured)~~ | vlm_probe.py Qwen3-VL-4B page 195 | 2026-12-18 | time one cold and one warm VLM call | DONE, foreground |
| ~~(not captured)~~ | codex exec -m gpt-6.1-terra art batch (task b6l6xtmc7) | 2026-12-18 | candidate art to .tmp/art, scratch only | FAILED, CODEX_EXIT=1 (usage limit), no live process |

No live processes from this session.
| (pid not captured) | python -I art/gen_art.py --budget-min 15 (task b9t6d3ij8) | 2026-12-18 | round 1 art candidates via ComfyUI 192.168.3.17 | RUNNING; log art/round1.log; stop only after verifying the PID command line | cap 15 min wall, ETA ~9 min |
| ~~(not captured)~~ | python -I art/gen_art.py --budget-min 15 (task b9t6d3ij8) | 2026-12-18 | round 1 art candidates | DONE exit 0 at 18:11, 9 of 14 made, no live process |
| 446740 (launcher 445296) | python -u -I art/gen_art.py --budget-min 15 (task bftbnyf5k) | 2026-12-18 18:41 | round 2: the 6 missing art subjects | DONE exit 0 at 18:47, no live process |
