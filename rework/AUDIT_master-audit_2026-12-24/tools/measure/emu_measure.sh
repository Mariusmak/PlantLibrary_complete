#!/usr/bin/env bash
# Audit: measure the test AVD with -gpu host against swiftshader_indirect. Read-only instance on its own port.
set -u
MODE="$1"; PORT=5560; SER="emulator-$PORT"
SDK="$LOCALAPPDATA/Android/Sdk"; EMU="$SDK/emulator/emulator.exe"; ADB="$SDK/platform-tools/adb.exe"
OUT=/g/Programmierung/PlantLibrary/.tmp/audit-2026-12-24/lead/emu; mkdir -p "$OUT"
LOCK=/g/Programmierung/PlantLibrary/.tmp/orchestrator/locks/EMULATOR
MINE="audit PlantLibrary gpu-measure"
if [ -e "$LOCK" ] && ! grep -q "$MINE" "$LOCK"; then echo "LOCK HELD by: $(cat "$LOCK")"; exit 3; fi
if [ ! -e "$LOCK" ]; then ( set -o noclobber; echo "$MINE $(date +%H:%M:%S)" > "$LOCK" ) || { echo "lock race lost"; exit 3; }; fi
cpu() { powershell -NoProfile -Command "[math]::Round((Get-Process -Name 'qemu-system-x86_64*' -ErrorAction SilentlyContinue | Measure-Object -Property CPU -Sum).Sum,1)" | tr -d '\r' | tr ',' '.'; }
cleanup() { "$ADB" -s "$SER" emu kill >/dev/null 2>&1; sleep 4; }
trap cleanup EXIT
T0=$(date +%s)
"$EMU" -avd plantlibrary_test_noGUI -port $PORT -read-only -no-window -no-audio -no-boot-anim -no-snapshot -gpu "$MODE" > "$OUT/emu_$MODE.log" 2>&1 &
"$ADB" -s "$SER" wait-for-device
for i in $(seq 1 120); do
  b=$("$ADB" -s "$SER" shell getprop sys.boot_completed 2>/dev/null | tr -d '\r'); [ "$b" = "1" ] && break; sleep 2
done
T1=$(date +%s); echo "mode=$MODE boot_s=$((T1-T0)) boot_completed=$b cpu_s_during_boot=$(cpu)"
"$ADB" -s "$SER" shell dumpsys SurfaceFlinger 2>/dev/null | grep -m2 -i "GLES\|renderer" | tr -d '\r'
sleep 20   # settle
c0=$(cpu); s0=$(date +%s.%N); sleep 30; c1=$(cpu); s1=$(date +%s.%N)
echo "idle_cores=$(python -c "print(round(($c1-$c0)/($s1-$s0),2))")"
PKG=$("$ADB" -s "$SER" shell pm list packages 2>/dev/null | tr -d '\r' | grep -c "com.plantlibrary.android")
echo "app_installed=$PKG"
if [ "$PKG" != "0" ]; then "$ADB" -s "$SER" shell monkey -p com.plantlibrary.android -c android.intent.category.LAUNCHER 1 >/dev/null 2>&1; else "$ADB" -s "$SER" shell am start -a android.settings.SETTINGS >/dev/null 2>&1; fi
sleep 6
"$ADB" -s "$SER" exec-out screencap -p > "$OUT/shot_${MODE}_1.png"
c0=$(cpu); s0=$(date +%s.%N)
for i in $(seq 1 24); do "$ADB" -s "$SER" shell input swipe 540 1700 540 700 250; "$ADB" -s "$SER" shell input swipe 540 700 540 1700 250; done
c1=$(cpu); s1=$(date +%s.%N)
echo "scroll_cores=$(python -c "print(round(($c1-$c0)/($s1-$s0),2))") scroll_wall_s=$(python -c "print(round($s1-$s0,1))")"
"$ADB" -s "$SER" shell dumpsys gfxinfo com.plantlibrary.android 2>/dev/null | grep -E "Total frames|Janky frames|50th|90th|95th|99th" | tr -d '\r'
"$ADB" -s "$SER" exec-out screencap -p > "$OUT/shot_${MODE}_2.png"
grep -i -m6 "gpu\|opengl\|vulkan\|angle" "$OUT/emu_$MODE.log" | cut -c1-200
