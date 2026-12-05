"""Which game of the PS2 trilogy this project is: the one place that names the original disc."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ISO_NAME = "Uchuu Senkan Yamato - Ankoku Seidan Teikoku no Gyakushuu (Japan).iso"
ORIGINAL = os.path.join(ROOT, ISO_NAME)
BOOT = "SLPS_251.61"

# Archive number (slot in the program's file-name table: 100-byte slots at $513010) -> DATA file name.
ARCH = {0: "DATA00", 1: "DATA01", 2: "DATA02", 11: "DATA11", 20: "DATA20"}
ARCH.update({60 + i: "DATAB%02d" % i for i in range(14)})
ARCH.update({88: "DATAD04", 89: "DATAD05", 90: "DATAR01", 91: "DATAA01"})

# The disc is full (4.70 GB): KAME.INF (1.6 GB of random filler, never read by the program) gives up
# sectors at its end for files that grow (tools/ps2/isopatch.py pad=).
PAD = "KAME.INF"

# References no running script uses that overlap real files (leftovers in unreferenced space): ignored when a
# file must move. (archive, sector, count, name): DATA00 +0x5D8EC, just after vrm/rogo.vrm, names omake.dat at
# 674 (the real one is at 1671), which would pin title2.dat (675-785).
STALE = {(0, 674, 124, "dat/omake.dat")}
