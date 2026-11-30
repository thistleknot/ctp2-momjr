# AGENTS.md — MoM mod data repo

Read `last_known_good.md` before any change. It records the last data commit and engine build that load to in-game turn 1,
and the commit that does not load. Start new work from the last known good data, not from the working tree.

- Generated files under `scen0000\` come from `tools\ctp2_generator.py` in the harness repo, never hand edits.
- Test each change set alone before combining it with others.
- The engine build needs the runtime DLL set listed in `last_known_good.md` before any launch.
