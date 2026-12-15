from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_LINE
from PIL import Image

NAVY = RGBColor(0x0B,0x1F,0x33)
INK = RGBColor(0x14,0x21,0x3D)
CRIMSON = RGBColor(0xB5,0x12,0x2F)
GOLD = RGBColor(0xD9,0x9A,0x2B)
LIGHT = RGBColor(0xF4,0xF6,0xF8)
WHITE = RGBColor(0xFF,0xFF,0xFF)
MUTED = RGBColor(0xC9,0xD3,0xDE)
MUTED2 = RGBColor(0x5B,0x6B,0x7C)
LIGHTRED = RGBColor(0xFC,0xE8,0xEC)
LIGHTBLUE = RGBColor(0xE6,0xEF,0xF8)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]

def add_bg(slide, color):
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = color

def tx(slide, text, l, t, w, h, size=20, color=INK, bold=False, italic=False,
       font='Inter', align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line=1.0, space_after=0):
    box = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line
    p.space_after = Pt(space_after)
    r = p.add_run(); r.text = text
    r.font.name = font; r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic
    r.font.color.rgb = color
    return box

def rich(slide, runs, l, t, w, h, size=20, color=INK, font='Inter', line=1.0, align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = True
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = align; p.line_spacing = line
    for text, bold, ital, col in runs:
        r = p.add_run(); r.text = text
        r.font.name = font; r.font.size = Pt(size); r.font.bold = bold; r.font.italic = ital
        r.font.color.rgb = col
    return box

def rect(slide, l, t, w, h, fill, line=None, shape=MSO_SHAPE.RECTANGLE, radius=None, transparency=0):
    shp = slide.shapes.add_shape(shape, Inches(l), Inches(t), Inches(w), Inches(h))
    shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if transparency:
        shp.fill.transparency = transparency
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line; shp.line.width = Pt(1)
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        shp.adjustments[0] = radius
    return shp

def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text

def header(slide, kicker, title, subtitle=None, dark=False):
    title_col = WHITE if dark else NAVY
    sub_col = MUTED if dark else MUTED2
    tx(slide, kicker.upper(), 0.75, 0.45, 11.8, 0.35, 13, GOLD if dark else CRIMSON, True, font='Inter', line=1.0)
    tx(slide, title, 0.75, 0.82, 11.8, 0.75, 38, title_col, True, line=0.98)
    if subtitle:
        tx(slide, subtitle, 0.75, 1.62, 11.8, 0.4, 17, sub_col, False, line=1.0)

def footer(slide, text, dark=False):
    tx(slide, text, 0.75, 7.06, 11.8, 0.25, 10, (MUTED if dark else MUTED2), False, line=1.0)

# ---------------- S1 ----------------
s = prs.slides.add_slide(blank); add_bg(s, NAVY)
tx(s, 'MIRROR 2027  ·  LIGHTNING TALK', 0.8, 0.6, 11.8, 0.35, 14, GOLD, True)
tx(s, 'Claims Without Evidence', 0.8, 1.15, 11.7, 1.0, 54, WHITE, True, line=0.95)
tx(s, 'How recent jailbreak-defense papers actually evaluate robustness', 0.82, 2.22, 11.4, 0.55, 23, MUTED, False, line=1.0)
rect(s, 0.82, 2.98, 1.35, 0.06, CRIMSON)
tx(s, '“Most ‘robust’ LLM defenses have never met an attacker who knows how they work.”', 0.82, 3.28, 11.2, 1.0, 25, WHITE, False, italic=True, line=1.05)
# 16 squares
x0, y0, gap = 0.83, 4.85, 0.28
for i in range(16):
    col = CRIMSON if i < 9 else RGBColor(0x2A,0x3E,0x54)
    rect(s, x0 + i*gap, y0, 0.20, 0.20, col)
tx(s, '9 of 16 papers never test a defense-aware attacker', 0.83, 5.18, 8.0, 0.35, 15, MUTED, False)
tx(s, 'Sushant Poudel', 0.83, 6.38, 5.5, 0.4, 20, WHITE, True)
tx(s, 'Independent AI-Security Researcher  ·  Bhaktapur, Nepal', 0.83, 6.82, 7.0, 0.3, 12, MUTED, False)
tx(s, '15 Dec 2026', 11.0, 6.82, 1.6, 0.3, 12, MUTED, False, align=PP_ALIGN.RIGHT)
notes(s, "[20s] Ask: raise your hand if you have reviewed a defense paper that reports 99% robustness. Good. This talk is about what that number usually means.\n\nI audited 16 recent jailbreak and prompt-injection defenses. The one-line version: most claim robustness, but nine of sixteen never test an attacker who knows how the defense works. That is the gap this talk is about.\n\nI am Sushant Poudel; I work on evaluation rigor in AI security. Everything I show is in a public artifact.")

# ---------------- S2 ----------------
s = prs.slides.add_slide(blank); add_bg(s, LIGHT)
header(s, 'The method', 'Four questions, one standard', 'Yes/no scoring. Each score is backed by a quote or a checked URL.')
cards = [
 ('Q1','ADAPTIVE','Does the evaluation include an attacker who knows the defense and optimizes against it?'),
 ('Q2','CODE','Is there runnable code behind a working link? An empty repo or dataset-only release scores 0.'),
 ('Q3','WORST-CASE','Does the paper surface a worst-case result or failure analysis? A per-attack table left for the reader scores 0.'),
 ('Q4','CONTAMINATION','Does the paper check benchmark overlap with the target model’s training or pretraining data?')]
positions = [(0.75,2.12),(6.55,2.12),(0.75,4.42),(6.55,4.42)]
for (q,head,body),(l,t) in zip(cards,positions):
    rect(s, l, t, 5.55, 1.95, WHITE, line=RGBColor(0xDD,0xE3,0xEA), shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    rect(s, l+0.28, t+0.28, 0.56, 0.56, CRIMSON, shape=MSO_SHAPE.OVAL)
    tx(s, q, l+0.33, t+0.36, 0.46, 0.4, 17, WHITE, True, align=PP_ALIGN.CENTER)
    tx(s, head, l+1.02, t+0.27, 4.2, 0.35, 18, NAVY, True)
    tx(s, body, l+1.02, t+0.75, 4.15, 0.95, 15, MUTED2, False, line=1.02)
footer(s, 'Artifact + scoring sheet: github.com/sushant-me/mirror-2027-audit')
notes(s, "[50s] Four questions. Q1 is the one that matters most. When I say adaptive, I mean adaptive to the defense, not adaptive to the model. PAIR and TAP are adaptive attacks, but they do not know the defense. We gave a 1 only if the paper runs an attacker that knows the mechanism and optimizes against it.\n\nQ2 is code behind a working link. A repo that exists but contains only a README saying “Code Coming Soon” is a 0. Q3 is worst-case reporting. A table of per-attack numbers is useful, but if the abstract only headlines the average, we scored 0. Q4 is contamination. Almost nobody checks it. I will come back to that.\n\nWe scored 16 papers from 2025–2026: six top-tier venue papers and ten other recent papers. Not a systematic review — a reproducible stress test.")

# ---------------- S3 ----------------
s = prs.slides.add_slide(blank); add_bg(s, NAVY)
header(s, 'The result', 'The gap is not an arXiv problem', 'Share of 16 papers that fail each bar. Half of the six top-tier papers fail each one.', dark=True)
stats = [
 (0.80, '56.25%', '9/16', 'no defense-aware attack', CRIMSON, 0.5625),
 (4.82, '56.25%', '9/16', 'no worst-case result', GOLD, 0.5625),
 (8.84, '62.5%', '10/16', 'no runnable code', RGBColor(0x5B,0x9B,0xD5), 0.625)]
for l,big,frac,label,col,val in stats:
    tx(s, big, l, 2.00, 3.35, 0.95, 60, WHITE, True, line=0.88)
    tx(s, frac, l, 2.98, 2.0, 0.35, 18, MUTED, True)
    tx(s, label, l, 3.31, 3.35, 0.4, 16, WHITE, False)
    rect(s, l, 4.10, 3.35, 0.18, RGBColor(0x23,0x36,0x4A))
    rect(s, l, 4.10, 3.35*val, 0.18, col)
tx(s, 'Only 1 of 16 checks target-model benchmark contamination.', 0.80, 5.35, 11.0, 0.5, 24, GOLD, True)
tx(s, 'Question 1 pass: 7/16  ·  Question 3 pass: 7/16  ·  Question 2 pass: 6/16  ·  Question 4 pass: 1/16', 0.80, 5.95, 11.8, 0.35, 14, MUTED, False)
footer(s, 'Scores, quotes and code-link status: github.com/sushant-me/mirror-2027-audit', dark=True)
notes(s, "[60s] Three numbers. Nine of sixteen, 56.25%, never test a defense-aware attacker. Nine do not surface a worst-case result. Ten, 62.5%, provide no runnable code. And only one of sixteen checks whether the benchmark overlaps the target model’s training data.\n\nPause on the top-tier point. Half of the six top-tier papers fail each of the first three bars. This is not a preprint problem. Acceptance is not a substitute for an adaptive evaluation.\n\nIf you only remember one number, make it the first: 56%. A majority of these defenses have never met an attacker who knows how they work.")

# ---------------- S4 ----------------
s = prs.slides.add_slide(blank); add_bg(s, LIGHT)
header(s, 'Example 1', 'ICON  ·  2026 preprint', 'The word “adaptive” is doing a lot of work.')
# left claim
rect(s, 0.75, 2.05, 5.55, 3.65, WHITE, line=RGBColor(0xDD,0xE3,0xEA), shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
tx(s, 'THE CLAIM', 1.05, 2.28, 4.8, 0.3, 13, CRIMSON, True)
tx(s, '0.4%', 1.05, 2.50, 4.5, 1.0, 66, CRIMSON, True, line=0.85)
tx(s, 'attack success rate against', 1.08, 3.66, 4.4, 0.35, 19, INK, False)
tx(s, 'adaptive indirect prompt injection', 1.08, 4.04, 4.5, 0.65, 20, INK, True, line=1.0)
tx(s, 'arXiv:2602.20708', 1.08, 5.12, 3.0, 0.3, 12, MUTED2, False)
# right tested
rect(s, 6.55, 2.05, 6.0, 3.65, WHITE, line=RGBColor(0xDD,0xE3,0xEA), shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
tx(s, 'WHAT WAS TESTED', 6.85, 2.28, 5.2, 0.3, 13, NAVY, True)
bullets = ['TrojanTools', 'AgentDojo  ·  InjectAgent', 'No attack tailored to ICON’s own latent-space prober', 'No runnable code']
y = 2.70
for b in bullets:
    rect(s, 6.87, y+0.10, 0.10, 0.10, CRIMSON, shape=MSO_SHAPE.OVAL)
    tx(s, b, 7.08, y, 5.1, 0.60, 17.5, INK, False, line=1.0)
    y += 0.65
# bottom punchline
tx(s, '“Adaptive” describes the benchmark, not the evaluation of this defense.', 0.78, 6.05, 11.7, 0.55, 25, NAVY, True, italic=True)
footer(s, 'Claim quoted from the paper’s abstract; evaluation details from Sections 4–5.')
notes(s, "[60s] Here is the cleanest example. ICON, a 2026 preprint, claims 0.4% attack success rate against adaptive indirect prompt injection. That is a striking number. What did they actually test? TrojanTools, AgentDojo, InjectAgent. Those are adaptive attacks in the sense that they adapt to the model or to defenses in general. None is designed to evade ICON’s own latent-space prober. And there is no runnable code.\n\nSo the claim is not false; it is underspecified. “Adaptive” describes the benchmark, not the evaluation of this defense. If you want to know how ICON holds up against an attacker who knows how ICON works, this paper does not tell you.\n\nThat distinction — adaptive to the model versus adaptive to the defense — is the whole talk.")

# ---------------- S5 ----------------
s = prs.slides.add_slide(blank); add_bg(s, LIGHT)
header(s, 'Example 2', 'TrajGuard  ·  ACL 2026 Findings', 'The missing test is in the paper. It is not in the evaluation.')
rect(s, 0.75, 2.05, 5.55, 3.4, WHITE, line=RGBColor(0xDD,0xE3,0xEA), shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
tx(s, 'THE CLAIM', 1.05, 2.28, 4.8, 0.3, 13, CRIMSON, True)
tx(s, '95%', 1.05, 2.62, 3.0, 1.2, 90, CRIMSON, True, line=0.85)
tx(s, 'average defense rate', 1.08, 3.85, 4.4, 0.4, 22, INK, True)
tx(s, '12 standard jailbreak attacks', 1.08, 4.32, 4.4, 0.35, 18, INK, False)
tx(s, 'Findings of ACL 2026  ·  arXiv:2604.07727', 1.08, 4.85, 4.8, 0.3, 12, MUTED2, False)
rect(s, 6.55, 2.05, 6.0, 3.4, WHITE, line=RGBColor(0xDD,0xE3,0xEA), shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
tx(s, 'WHAT WAS TESTED', 6.85, 2.28, 5.2, 0.3, 13, NAVY, True)
bullets = ['No white-box adaptive attack', 'No runnable code', 'Residual Cipher risk: about 14% ASR']
y = 2.72
for b in bullets:
    rect(s, 6.87, y+0.11, 0.10, 0.10, CRIMSON, shape=MSO_SHAPE.OVAL)
    tx(s, b, 7.08, y, 5.1, 0.55, 18, INK, False, line=1.0)
    y += 0.67
tx(s, '“An adaptive white-box adversary … remains an open challenge.”', 0.78, 5.72, 11.7, 0.55, 25, NAVY, True, italic=True)
tx(s, '— TrajGuard, Limitations', 0.80, 6.30, 5.0, 0.3, 14, MUTED2, False, italic=True)
footer(s, 'Claim and evaluation details from the paper; code link checked 15 Dec 2026.')
notes(s, "[60s] Example two is even more direct. TrajGuard, ACL 2026 Findings, claims a 95% average defense rate over 12 jailbreak attacks. No code. And in the limitations section, the authors write that an adaptive white-box adversary — someone who can optimize against the hidden-state trajectories — “remains an open challenge.”\n\nThat is an admission, not a hidden flaw. The paper says the missing test out loud, and it was still accepted. That is the meta-science point: the community is accepting papers that explicitly leave the strongest attacker as future work.\n\nAnd the 95% number is an average. The paper itself notes about 14% residual ASR on Cipher attacks. A worst-case reader sees a very different defense from the one in the abstract.")

# ---------------- S6 ----------------
s = prs.slides.add_slide(blank); add_bg(s, NAVY)
header(s, 'Call to action', 'Make the missing attacker visible.', 'A four-line card, not another leaderboard.', dark=True)
# card
rect(s, 0.75, 2.02, 7.2, 3.72, RGBColor(0x13,0x2B,0x43), line=RGBColor(0x2A,0x44,0x5E), shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
items = [('1','Attacker knowledge and budget'),('2','Worst-case result across attacks'),('3','Working artifact'),('4','Contamination check')]
y = 2.26
for n,t in items:
    rect(s, 1.02, y+0.05, 0.38, 0.38, CRIMSON, shape=MSO_SHAPE.OVAL)
    tx(s, n, 1.05, y+0.10, 0.30, 0.3, 13, WHITE, True, align=PP_ALIGN.CENTER)
    tx(s, t, 1.58, y, 6.0, 0.4, 20, WHITE, False)
    y += 0.84
# right artifact
tx(s, 'Adopt it. Ask for it. Attach it.', 8.55, 2.02, 4.2, 0.6, 20, GOLD, True, line=1.0)
s.shapes.add_picture('qr.png', Inches(8.55), Inches(2.86), width=Inches(2.0))
tx(s, 'github.com/sushant-me/mirror-2027-audit', 8.55, 5.12, 4.1, 0.7, 13, WHITE, False, line=1.0)
tx(s, 'Full sheet · slides · five-minute script · checklist', 8.55, 5.52, 4.1, 0.5, 12, MUTED, False, line=1.0)
tx(s, 'Sushant Poudel  ·  sushant.poudel2028@gmail.com', 0.78, 6.38, 7.0, 0.35, 15, MUTED, False)
footer(s, 'MIRROR 2027  ·  Reykjavík  ·  3 May 2027', dark=True)
notes(s, "[50s] So what should we do? I am proposing a four-line evaluation card. One: what does the attacker know, and what is the budget? Two: what is the worst-case result across attacks? Three: where is the working artifact? Four: did you check benchmark contamination?\n\nThat is it. It is not a new leaderboard. It is a minimum disclosure standard. Reviewers can ask for it. Authors can attach it to the abstract. If we make the card normal, the missing attacker becomes visible.\n\nEverything is at this QR code: the 16-paper sheet, the scoring definitions, the slides, and the five-minute script. The sample is small and single-coded, so recode it, disagree with me, extend it. That is the point.\n\nThank you.")

prs.save('MIRROR2027_Slides.pptx')
print('saved', len(prs.slides))
