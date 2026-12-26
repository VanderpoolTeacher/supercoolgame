"""Makes the three PDFs. Needs Google Chrome and the Python markdown package."""
import pathlib, shutil, subprocess, markdown

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent
CHROME = next(c for c in map(shutil.which, ["google-chrome", "google-chrome-stable", "chromium", "chrome"]) if c)
CSS = """@page{size:Letter;margin:.7in .75in}body{font:400 10.8pt/1.45 Poppins,'Segoe UI',sans-serif;color:#18202b}
h1,h2,h3{font-family:Fredoka,Poppins,sans-serif;color:#004aad;line-height:1.1;break-after:avoid}h1{font-size:25pt;margin:0 0 .15in}h2{font-size:17pt;margin:.24in 0 .07in}h3{font-size:13pt;margin:.16in 0 .05in}
table{border-collapse:collapse;width:100%;margin:.08in 0 .13in}th,td{border:1px solid #7b8794;padding:4px 8px;text-align:left;vertical-align:top;font-size:9.8pt}th{background:#e4eefc}tr,table{break-inside:avoid}
p,ul,ol{margin:.06in 0}li{margin:2px 0}hr{display:none}a{color:#004aad}.part{break-before:page}.cover{display:block;width:5.4in;margin:0 auto .1in}.letter{font-size:12.5pt;line-height:1.6}"""


def part(name, cls=""):
    text = (OUT / name).read_text(encoding="utf8")
    return f'<div class="part {cls}">' + markdown.markdown(text, extensions=["tables", "sane_lists"]) + "</div>"


def pdf(src, name):
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=4000",
                    f"--print-to-pdf={OUT / name}", src.as_uri()], check=True, capture_output=True, timeout=120)


guide = HERE / "guide.tmp.html"
first = part("lesson-plan.md").replace('class="part "', "", 1)
guide.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>The Super Cool Story: teacher guide</title><link rel="stylesheet" href="fonts.css"><style>{CSS}</style>'
                 f'<img class="cover" src="img/cover.png" alt="">{first}{part("rubric-and-answer-key.md")}{part("family-letter.md", "letter")}</html>', encoding="utf8")
pdf(guide, "teacher-guide.pdf")
guide.unlink()
pdf(HERE / "worksheets.html", "student-worksheets.pdf")
pdf(HERE / "cards.html", "cards-and-poster.pdf")
print("done")
