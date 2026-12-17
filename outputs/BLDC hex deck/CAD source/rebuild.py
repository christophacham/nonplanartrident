"""Run with Python and CadQuery 2.8.0. All lengths in mm."""
from pathlib import Path
import os, sys, subprocess

def main():
    os.chdir(Path(__file__).resolve().parent)
    Path("results").mkdir(exist_ok=True)
    def run(script, *args):
        subprocess.run([sys.executable, script, *args], check=True)
    run("models.py","base")
    for index in range(4):
        run("models.py",str(index))
    run("models.py","bundle")
    run("testtile.py")
    run("coupon.py")
    run("podtest.py")
    run("fitprobe.py")
    run("hardware.py")
    run("validate.py")

if __name__ == "__main__":
    main()
