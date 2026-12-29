#!/usr/bin/env python3
"""
Reapply the clempilot name and logo on top of a fresh sunnypilot version. Safe to run more than once.

After pulling in a new sunnypilot version:
  1. bring back our own files:  git checkout <previous clempilot commit> -- README.md openpilot/selfdrive/assets/clempilot \
       openpilot/sunnypilot/common/version.h .github/ISSUE_TEMPLATE
  2. run this script, and fix whatever it lists under "NEEDS A LOOK" by hand
  3. rebuild the remote settings pages:  python openpilot/sunnypilot/sunnylink/tools/compile_settings_ui.py

Licenses, copyright headers, the terms of service, and text about sunnypilot's own servers or
sponsorship are left alone on purpose. Don't run update_translations.py, it drops translated text.
"""
import glob
import io
import os
import re
import subprocess
import sys
import tokenize

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
UI = "openpilot/selfdrive/ui"

# "sunnypilot" as a word in a sentence, not in a path, URL or module name. "\nsunnypilot" in source is a word too
NAME = re.compile(r"(?:(?<=\\n)|(?<![\w./@-]))sunnypilot(?![\w/@-]|\.(?=\w))")

# sentences that really are about sunnypilot
KEEP = (
  "Become a sponsor of sunnypilot", "Become a sunnypilot Sponsor", "become a sunnypilot sponsor",
  "upload your driving data to sunnypilot servers", "part of sunnypilot's core functionality",
)

# (file, sunnypilot's text, our text)
LITERALS = [
  ("openpilot/selfdrive/selfdrived/alerts_offroad.json",
   "Please select your vehicle manually at https://www.sunnylink.ai/. Need help? Visit https://community.sunnypilot.ai/",
   "Please select your vehicle manually in Settings > Vehicle, or at https://www.sunnylink.ai/. Need help? Visit https://github.com/cobycodes/openpilot"),
  ("openpilot/selfdrive/selfdrived/alerts_offroad.json",
   "Please visit https://community.sunnypilot.ai/ and share your device's Dongle ID for troubleshooting.",
   "Please stop using clempilot until this is resolved, and check the drive log for troubleshooting."),
  (f"{UI}/layouts/settings/firehose.py", "clempilot learns to drive", "openpilot learns to drive"),
  (f"{UI}/mici/layouts/settings/firehose.py", "clempilot learns to drive", "openpilot learns to drive"),
  (f"{UI}/mici/layouts/onboarding.py", "helps improve openpilot and clempilot for everyone", "helps improve openpilot for everyone"),
  (f"{UI}/mici/layouts/onboarding.py",
   '"welcome to clempilot", "scroll to continue",\n                    gui_app.texture("icons_mici/setup/green_info.png", 64, 64)',
   '"welcome to clempilot", "scroll to continue",\n                    gui_app.texture("clempilot/logo.png", 64, 64)'),
  (f"{UI}/layouts/sidebar.py", '"images/button_home.png"', '"clempilot/logo.png"'),
  ("openpilot/system/ui/spinner.py", '"../../sunnypilot/selfdrive/assets/images/spinner_sunnypilot.png"', '"clempilot/spinner.png"'),
  ("openpilot/system/manager/process_config.py", ":/sunnypilot:rw", ":/clempilot:rw"),
  (f"{UI}/sunnypilot/layouts/home.py", "FontWeight.AUDIOWIDE", "FontWeight.BOLD"),
  (f"{UI}/sunnypilot/mici/layouts/home.py", "FontWeight.AUDIOWIDE", "FontWeight.BOLD"),
  ("openpilot/system/ui/sunnypilot/widgets/screen_saver.py", "FontWeight.AUDIOWIDE", "FontWeight.BOLD"),
  # logo next to the name on the big home screen
  (f"{UI}/sunnypilot/layouts/home.py",
   "BRAND_DESC_SPACING = 12\n\n\nclass HomeLayoutSP(HomeLayout):\n",
   "BRAND_DESC_SPACING = 12\nBRAND_LOGO_SIZE = 64\nBRAND_LOGO_SPACING = 16\n\n\nclass HomeLayoutSP(HomeLayout):\n" +
   "  def __init__(self):\n    super().__init__()\n" +
   '    self._brand_logo = gui_app.texture("clempilot/logo.png", BRAND_LOGO_SIZE, BRAND_LOGO_SIZE)\n\n'),
  (f"{UI}/sunnypilot/layouts/home.py",
   "    gui_label(brand_rect, brand, BRAND_FONT_SIZE, rl.WHITE, font_weight=FontWeight.BOLD)\n",
   "    gui_label(brand_rect, brand, BRAND_FONT_SIZE, rl.WHITE, font_weight=FontWeight.BOLD)\n\n" +
   "    logo_x = brand_rect.x - BRAND_LOGO_SPACING - BRAND_LOGO_SIZE\n" +
   "    if logo_x >= version_left:\n" +
   "      logo_y = self.header_rect.y + (self.header_rect.height - BRAND_LOGO_SIZE) / 2\n" +
   "      rl.draw_texture_v(self._brand_logo, rl.Vector2(int(logo_x), int(logo_y)), rl.WHITE)\n"),
]


def read(path: str) -> str:
  with open(path, encoding="utf8") as f:
    return f.read()


def write(path: str, text: str) -> None:
  with open(path, "w", encoding="utf8") as f:
    f.write(text)


def rename(text: str, name: str = "clempilot") -> str:
  return text if any(k in text for k in KEEP) else NAME.sub(name, text)


def is_brand_label(line: str) -> bool:
  # a bare "sunnypilot" string is usually a repo or folder name, except in these spots
  return re.search(r"(brand = |self\.text = |UnifiedLabel\()", line) is not None


def ui_strings(source: str):
  """Every one-line string token on screen-facing code that names sunnypilot"""
  lines = source.splitlines(True)
  for t in tokenize.generate_tokens(io.StringIO(source).readline):
    if t.type not in (tokenize.STRING, tokenize.FSTRING_MIDDLE) or "sunnypilot" not in t.string:
      continue
    if t.string.startswith(('"""', "'''")) or t.start[0] != t.end[0]:
      continue
    if t.string.strip("\"'") == "sunnypilot" and not is_brand_label(lines[t.start[0] - 1]):
      continue
    yield t


def rename_python() -> int:
  count = 0
  for path in subprocess.check_output(["git", "ls-files", f"{UI}/*.py", "openpilot/system/ui/*.py"], text=True).split():
    if "/tests/" in path:
      continue
    source = read(path)
    lines = source.splitlines(True)
    for t in reversed(list(ui_strings(source))):
      row, start, end = t.start[0] - 1, t.start[1], t.end[1]
      line = lines[row]
      # use the source text, f-string tokens have their braces unescaped
      new = line[:start] + rename(line[start:end]) + line[end:]
      count += new != line
      lines[row] = new
    if "".join(lines) != source:
      write(path, "".join(lines))
  return count


def rename_translations() -> None:
  # change both the original and the translated text, so existing translations keep matching
  for path in glob.glob(f"{UI}/translations/app*.po*"):
    blocks = read(path).split("\n\n")
    for i, block in enumerate(blocks):
      lines = block.split("\n")
      flat = "".join(re.sub(r'^(msg\w+(\[\d\])? )?"|"$', "", line) for line in lines if not line.startswith("#"))
      if not any(k in flat for k in KEEP):
        name = "openpilot" if "Firehose Mode allows" in flat else "clempilot"
        blocks[i] = "\n".join(line if line.startswith("#") else rename(line, name) for line in lines)
    write(path, "\n\n".join(blocks))


def main() -> int:
  os.chdir(ROOT)
  problems = []

  print(f"renamed {rename_python()} on-screen strings")

  alerts = "openpilot/selfdrive/selfdrived/alerts_offroad.json"
  write(alerts, rename(read(alerts)))

  for path, old, new in LITERALS:
    text = read(path) if os.path.exists(path) else ""
    if new in text:
      continue
    if old in text:
      write(path, text.replace(old, new))
    else:
      problems.append(f"{path}: sunnypilot changed this text: {old.strip().splitlines()[0]}")

  for path in glob.glob("openpilot/sunnypilot/sunnylink/settings_ui_src/**/*.yaml", recursive=True):
    write(path, "".join(line if line.lstrip().startswith("#") else rename(line) for line in read(path).splitlines(True)))

  rename_translations()

  for path in ("openpilot/selfdrive/assets/clempilot/logo.png", "openpilot/selfdrive/assets/clempilot/spinner.png"):
    if not os.path.exists(path):
      problems.append(f"{path} is missing, see step 1 at the top of this script")
  for path in ("LICENSE", "LICENSE.md"):
    if not os.path.exists(path):
      problems.append(f"{path} is missing, it has to stay")
  version = "openpilot/sunnypilot/common/version.h"
  if re.search(r'SUNNYPILOT_VERSION "20\d\d\.', read(version)):
    problems.append(f"{version} has sunnypilot's version, see step 1 at the top of this script")
  if "SUNNYPILOT LLC" not in read("README.md"):
    problems.append("README.md: the license acknowledgment is missing")

  if problems:
    print("\nNEEDS A LOOK:")
    print("\n".join(f"  - {p}" for p in problems))
  return int(bool(problems))


if __name__ == "__main__":
  sys.exit(main())
