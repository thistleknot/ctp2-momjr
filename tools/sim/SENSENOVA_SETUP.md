# SenseNova-Decision-4B Q4 Setup (CTP2 Headless Sim)

Audited upstream commit: `OpenSenseNova/SenseNova-Decision` (`main` @ `02e00fdaecdc13005db3bac045d72488df446e48`, Apache-2.0).

This setup is **optional** and **not required** for offline mock smoke tests (`run_sim.py --p1-backend sensenova --sensenova-mode mock`). Do **not** download weights or run CUDA builds while Klein holds the GPU.

## 1. Required 3-line Q4 `--worker` patch

`src/llama.cpp/tools/server/sensenova-decision-infer.cpp` calls `mtmd_init_from_file(vision_path, ...)` unconditionally (line 439), even for text-only structured JSON. Because Q4 splits `mmproj-SenseNova-Decision-4B-F16.gguf` into a second file, stock `main()` rejects `MODEL.gguf MMPROJ.gguf --worker` (lines 589–594 only accept `argc == 2 || argc == 3`).

Apply this diff to `src/llama.cpp/tools/server/sensenova-decision-infer.cpp` (verified against commit `02e00fda`):

```diff
--- a/src/llama.cpp/tools/server/sensenova-decision-infer.cpp
+++ b/src/llama.cpp/tools/server/sensenova-decision-infer.cpp
@@ -589,6 +589,7 @@ int main(int argc, char ** argv) {
-    if (argc != 2 && argc != 3) {
+    if (argc < 2 || argc > 4) {
         print_usage(std::cerr);
         return 2;
     }
-    const bool worker = argc == 3 && std::string(argv[2]) == "--worker";
-    const char * vision_path = argc == 3 && !worker ? argv[2] : argv[1];
+    const bool worker = (argc == 3 && std::string(argv[2]) == "--worker") ||
+                        (argc == 4 && std::string(argv[3]) == "--worker");
+    if (argc == 4 && !worker) { print_usage(std::cerr); return 2; }
+    const char * vision_path = (argc == 4 || (argc == 3 && !worker)) ? argv[2] : argv[1];
```

Check all CLI forms after patching:
- `MODEL.gguf < req.json` (`argc=2`, `worker=false`, `vision_path=MODEL`)
- `MODEL.gguf MMPROJ.gguf < req.json` (`argc=3`, `worker=false`, `vision_path=MMPROJ`)
- `MODEL.gguf --worker` (`argc=3`, `worker=true`, `vision_path=MODEL`)
- `MODEL.gguf MMPROJ.gguf --worker` (`argc=4`, `worker=true`, `vision_path=MMPROJ`)

## 2. Q4 GGUF weights download (manual — do not auto-run)

Total size: **3.435 GB decimal / 3.20 GiB** (fits comfortably with >20 GB free; full single-file `model.gguf` is 9.11 GB and tight on `H:`).

```powershell
$ModelDir = "H:\Models\SenseNova-Decision-4B-Q4"
New-Item -ItemType Directory -Force -Path $ModelDir | Out-Null

curl.exe -L -C - -o "$ModelDir\SenseNova-Decision-4B-Q4_K_M.gguf" `
  "https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4/resolve/main/SenseNova-Decision-4B-Q4_K_M.gguf"

curl.exe -L -C - -o "$ModelDir\mmproj-SenseNova-Decision-4B-F16.gguf" `
  "https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4/resolve/main/mmproj-SenseNova-Decision-4B-F16.gguf"
```

Expected sizes:
- `SenseNova-Decision-4B-Q4_K_M.gguf`: `2634.7 MiB`
- `mmproj-SenseNova-Decision-4B-F16.gguf`: `641.3 MiB`

## 3. Windows build notes (when GPU is free)

Upstream `run.cmd` hardcodes `-G "Visual Studio 17 2022"`, which fails on this host (`H:\BuildTools` ships MSVC `14.51.36231` / VS 2026, `cmake 4.1.1` lacks VS 18, and `ninja` is missing).

1. Install `ninja` into the build PATH (e.g., `winget install Ninja-build.Ninja`).
2. From an x64 MSVC Developer shell (`vcvars64.bat`) inside your `SenseNova-Decision` checkout:

```cmd
cmake -S . -B build\windows -G Ninja -DCMAKE_BUILD_TYPE=Release ^
  -DCMAKE_CUDA_ARCHITECTURES=75 ^
  -DCMAKE_CUDA_FLAGS=-allow-unsupported-compiler
cmake --build build\windows --config Release --target sensenova-decision-infer --parallel 4
```

Set `SENSENOVA_DECISION_MAX_CTX=4096` to bound VRAM to ~4–5 GB on the Quadro RTX 5000 Max-Q (16 GiB).

## 4. Runner commands

Offline mock replay (no GPU, no weights, no game launch):

```powershell
C:\Users\user\py310\Scripts\python.exe Scenarios\mom\tools\sim\sensenova_ctp2_bridge.py --self-test
C:\Users\user\py310\Scripts\python.exe Scenarios\mom\tools\sim\run_sim.py `
  --p1-backend sensenova --sensenova-mode mock `
  --replay-snap .tmp\mom_snap_400t_v842_life.jsonl
```

Live patched Q4 `--worker` run (requires GPU free + built binary + downloaded weights):

```powershell
C:\Users\user\py310\Scripts\python.exe Scenarios\mom\tools\sim\run_sim.py `
  --civ life --turns 50 --p1-backend sensenova --sensenova-mode worker `
  --sensenova-bin "<repo>\build\windows\bin\sensenova-decision-infer.exe" `
  --sensenova-model "H:\Models\SenseNova-Decision-4B-Q4\SenseNova-Decision-4B-Q4_K_M.gguf" `
  --sensenova-mmproj "H:\Models\SenseNova-Decision-4B-Q4\mmproj-SenseNova-Decision-4B-F16.gguf" `
  --sensenova-max-ctx 4096
```

## Known actuator limit

`human_driver.py` currently exposes only 5 UI actuators (`queue_defender`, `queue_unit_alt`, `settle_city`, `fortify_guard`, `end_turn`) — no settler movement, exploration, attack, diplomacy, or spell casting. Replacing JEV with SenseNova-Decision alone improves strategic selection, not missing actuators.
