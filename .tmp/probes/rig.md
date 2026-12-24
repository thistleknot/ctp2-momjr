# Probe rig (S5-0)

Isolated headless tree for SLIC probes. Live `Scenarios/mom` is never edited by the rig.

## Tree

- `H:/Program Files(x86)/Activision/Call To Power 2/.tmp/headless-probe/`
  - `ctp2_program/` real copy of `headless-800x600/ctp2_program` (runtime-backup-*, .map-x64-backup-*, _dbgcrt_staged and .git excluded; 997M). Saves, logs and `userprofile.txt` are real copies.
  - `ctp2_data` symlink to live `ctp2_data`.
  - `Scenarios/` real dir: symlinks to every live pack except `mom` (same names); `mom/` real copy of `packicon.tga`, `packlist.txt`, `scen0000/` (no `.git`).
- Probe edits exist only in the copy: `scen0000/default/gamedata/zz_probe.slc` (new), one `#include "zz_probe.slc"` line at the end of `scenario.slc`, and `MOM_PROBE_ALIVE` / `MOM_PROBE_S52` lines at the end of `english/gamedata/scen_str.txt`.

## Run a probe

1. Process check first: `ps -W | grep -i ctp2`. Never kill a process you did not start. Stop only by the PID you captured from your own launch.
2. Enable S5-2 (optional, not for S5-0): in the copy's `zz_probe.slc`, change `probeOn = 0;` to `probeOn = 1;`. Default is 0.
3. Run from Git Bash:
   `UIWALK_INSTALL_ROOT="H:/Program Files(x86)/Activision/Call To Power 2/.tmp/headless-probe" C:/Users/user/py310/Scripts/python.exe -I uiwalk.py --run steps/<probe>.json --save none --marker none --use-debug-exe`
   Run it from `Scenarios/mom/tools/uiwalk`. The steps file is not written yet (S5-1). Its boot must select MoM by the two-level dialog path (index 3, then 0), never index 8. The boot screenshot must show Peasants.
4. Output: the messagebox shows `PROBE_ALIVE turn N` on each human turn, and `PROBE_S52 ai_delta X control_delta Y` when S5-2 is on. Read them from the saved screenshots. Engine stdout goes to `runs/engine_stdout.log`, but ctp2.exe is WINDOWS_GUI, so probe text is not expected there.
5. Verify each run: the "Launch mode" and "Executable" lines, and the PROBE_ALIVE text in a capture.

Channel: messagebox (pixels). Cost: the alertbox blocks the turn loop until its close button is clicked, so each probe turn needs a close click.

## Refresh the mom copy after a regen of live scen0000

Run from Git Bash. The copy overwrites `scenario.slc` and `scen_str.txt`, so the probe lines are re-applied afterwards.

```
L="H:/Program Files(x86)/Activision/Call To Power 2/Scenarios/mom"
P="H:/Program Files(x86)/Activision/Call To Power 2/.tmp/headless-probe/Scenarios/mom"
tar -C "$L" --exclude=.git -cf - scen0000 | tar -C "$P" -xf -
printf '#include "zz_probe.slc"\n' >> "$P/scen0000/default/gamedata/scenario.slc"
printf 'MOM_PROBE_ALIVE\t\t"PROBE_ALIVE turn {MomProbeTurn}"\r\n' >> "$P/scen0000/english/gamedata/scen_str.txt"
printf 'MOM_PROBE_S52\t\t"PROBE_S52 ai_delta {MomProbeCreated} control_delta {MomProbeCtrl}"\r\n' >> "$P/scen0000/english/gamedata/scen_str.txt"
```

After a refresh, `diff -rq "$L/scen0000" "$P/scen0000"` should show only `scenario.slc`, `scen_str.txt` and `zz_probe.slc`.

## Do not use

- `tools/uiwalk/probe_long_game.py` writes into the LIVE `Scenarios/mom/scen0000` and restores it in a finally block. A killed run leaves the live scenario modified. Use this rig instead.

## Known gaps (NOT TESTED)

- The `location MomProbeP1Cap;` global and the struct copy `MomProbeP1Cap = probeCity.location;` are unverified SLIC forms. The first launch is the compile check.
- The Message-based readout has not run yet.
