#!/usr/bin/env python3
"""Draws the glass badges at the top of the README as plain SVG files.
Run:  python3 scripts/make_badges.py   (writes assets/badges/*.svg)
No animation on purpose: calm for sensory-sensitive readers. Logos are from Simple Icons (CC0)."""
import os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets", "badges")
os.makedirs(OUT, exist_ok=True)

# Simple Icons paths (24x24 viewBox, CC0). Hand-drawn icons for the rest.
ICONS = {
 "claude": "m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2247.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0607-.7468.2307-.2429 1.9064-1.3114Z",
 "gemini": "M11.04 19.32Q12 21.51 12 24q0-2.49.93-4.68.96-2.19 2.58-3.81t3.81-2.55Q21.51 12 24 12q-2.49 0-4.68-.93a12.3 12.3 0 0 1-3.81-2.58 12.3 12.3 0 0 1-2.58-3.81Q12 2.49 12 0q0 2.49-.96 4.68-.93 2.19-2.55 3.81a12.3 12.3 0 0 1-3.81 2.58Q2.49 12 0 12q2.49 0 4.68.96 2.19.93 3.81 2.55t2.55 3.81",
 # hand-drawn, 24x24, stroke style
 "licence": "M12 2.5 4.5 5.6v5.7c0 4.6 3.1 8.5 7.5 10.2 4.4-1.7 7.5-5.6 7.5-10.2V5.6L12 2.5Zm-1.2 13.3-3.3-3.3 1.4-1.4 1.9 1.9 4.4-4.4 1.4 1.4-5.8 5.8Z",
 "tests": "M9 2.5h6v1.8h-1v4.6l5.3 9.1c.7 1.2-.2 2.7-1.6 2.7H6.3c-1.4 0-2.3-1.5-1.6-2.7L10 8.9V4.3H9V2.5Zm2.8 7-3.6 6.2h7.6l-3.6-6.2h-.4Z",
 "book": "M5 3.5h12.5a1.5 1.5 0 0 1 1.5 1.5v14a1.5 1.5 0 0 1-1.5 1.5H6.5A2.5 2.5 0 0 1 4 18V4.5a1 1 0 0 1 1-1Zm1 1.8v10.9c.3-.1.6-.2 1-.2H17V5.3H6Zm1 12.5c-.55 0-1 .25-1 .6s.45.6 1 .6h10v-1.2H7Z",
 "lock": "M12 2.5a4.5 4.5 0 0 0-4.5 4.5v2.5H6.5A1.5 1.5 0 0 0 5 11v9a1.5 1.5 0 0 0 1.5 1.5h11A1.5 1.5 0 0 0 19 20v-9a1.5 1.5 0 0 0-1.5-1.5h-1V7A4.5 4.5 0 0 0 12 2.5Zm-2.7 4.5a2.7 2.7 0 0 1 5.4 0v2.5H9.3V7Zm2.7 6.2a1.5 1.5 0 0 1 .8 2.8v1.7h-1.6V16a1.5 1.5 0 0 1 .8-2.8Z",
}
def icon_path(name):  # openai svg lives next to the old video assets; fall back to a speech-bubble
    return ICONS[name]

OPENAI = None
for p in (os.path.join(HERE, "..", "..", "launch", "install-video", "assets", "openai.svg"),):
    if os.path.exists(p):
        m = re.search(r' d="([^"]+)"', open(p).read())
        if m: OPENAI = m.group(1)
ICONS["openai"] = OPENAI or "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18Zm0 2a7 7 0 1 1 0 14 7 7 0 0 1 0-14Z"

# label (small, top), value (bold), icon, orb colours (light, deep), link target is set in the README
BADGES = [
 ("licence", "LICENCE",       "MIT · free",    "licence", ("#F4FF9A", "#B9DB1E")),
 ("claude",  "WORKS IN",      "Claude",        "claude",  ("#FFB08A", "#D97757")),
 ("chatgpt", "WORKS IN",      "ChatGPT",       "openai",  ("#7BE9C0", "#10A37F")),
 ("gemini",  "WORKS IN",      "Gemini",        "gemini",  ("#C9B6FF", "#6E56CF")),
 ("tests",   "TESTS",         "published",     "tests",   ("#8FE3FF", "#2D9CDB")),
 ("sources", "EVERY RULE",    "has a source",  "book",    ("#FFB3D6", "#FF4F9E")),
 ("private", "PRIVATE",       "no account",    "lock",    ("#FFE08A", "#F0A100")),
]

try:
    from PIL import ImageFont
    _f = {}
    def tw(s, size, bold):
        key = (size, bold)
        if key not in _f:
            for path in ("/System/Library/Fonts/Helvetica.ttc", "/Library/Fonts/Arial Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
                if os.path.exists(path):
                    _f[key] = ImageFont.truetype(path, size, index=1 if (bold and path.endswith(".ttc")) else 0); break
            else:
                _f[key] = None
        f = _f[key]
        return f.getlength(s) if f else len(s) * size * (0.62 if bold else 0.56)
except Exception:
    def tw(s, size, bold): return len(s) * size * (0.62 if bold else 0.56)

H, R = 48, 24
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

def make(slug, label, value, icon, cols, mode):
    """mode 'dark' = smoky translucent glass (for night mode), 'light' = clear white glass (for day mode)."""
    light, deep = cols
    ink = '#1A1710' if slug in ('licence', 'private') else '#fff'
    lw = tw(label, 9, True) + len(label) * 1.0
    textw = max(lw, tw(value, 15, True))
    W = int(round(52 + textw + 20))
    if mode == "dark":
        body = '<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".20"/><stop offset="1" stop-color="#fff" stop-opacity=".07"/></linearGradient>'
        base = '#2A2623'; baseop = '.72'; rim = '#fff'; rimop = '.28'; t1 = '#fff'; t1op = '.62'; t2 = '#fff'; shadow = ''
    else:
        body = '<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity=".55"/></linearGradient>'
        base = '#E9E4DE'; baseop = '.55'; rim = '#161413'; rimop = '.16'; t1 = '#161413'; t1op = '.58'; t2 = '#161413'
        shadow = f'<rect x="1" y="3" width="{W-2}" height="{H-2}" rx="{R}" fill="#161413" opacity=".07"/>'
    sub = H + 3
    s = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{sub}" viewBox="0 0 {W} {sub}" role="img" aria-label="{html.escape(label.title())} {html.escape(value)}">
  <title>{html.escape(label.title())}: {html.escape(value)}</title>
  <defs>{body}</defs>
  {shadow}
  <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="{R-.5}" fill="{base}" fill-opacity="{baseop}"/>
  <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="{R-.5}" fill="url(#g)"/>
  <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="{R-.5}" fill="none" stroke="{rim}" stroke-opacity="{rimop}"/>
  <circle cx="26" cy="{H/2}" r="15" fill="{deep}"/>
  <g transform="translate({26-8} {H/2-8}) scale({16/24})"><path d="{ICONS[icon]}" fill="{ink}"/></g>
  <text x="52" y="{H/2-5}" font-family="{FONT}" font-size="9" font-weight="700" letter-spacing="1" fill="{t1}" fill-opacity="{t1op}">{html.escape(label)}</text>
  <text x="52" y="{H/2+12}" font-family="{FONT}" font-size="15" font-weight="700" fill="{t2}">{html.escape(value)}</text>
</svg>
'''
    with open(os.path.join(OUT, slug + ("" if mode == "dark" else "-light") + ".svg"), "w") as fh: fh.write(s)
    return W

for b in BADGES:
    for m in ('dark', 'light'):
        make(*b, m)
print('ok')
