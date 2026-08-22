import base64, pathlib

A = pathlib.Path(__file__).parent
b64 = base64.b64encode((A / "avatar.png").read_bytes()).decode()

THEMES = {
    "light": dict(bg="#FFFFFF", bd="#D0D7DE", tx="#1F2328", mu="#59636E", ac="#0969DA"),
    "dark":  dict(bg="#0D1117", bd="#30363D", tx="#E6EDF3", mu="#9198A1", ac="#4493F8"),
}
MONO = "ui-monospace,SFMono-Regular,SF Mono,Menlo,Consolas,Liberation Mono,monospace"

TPL = '''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="280" viewBox="0 0 900 280" role="img" aria-label="Lijuan Tang, backend and AI engineer, LLM inference systems">
<title>Lijuan Tang &#8212; backend &amp; AI engineer / LLM inference systems</title>
<rect x="0.5" y="0.5" width="899" height="279" rx="12" fill="{bg}" stroke="{bd}"/>
<image x="58" y="54" width="144" height="144" href="data:image/png;base64,{b64}"/>
<text x="250" y="74" font-family="{mono}" font-size="34" fill="{mu}">Hello</text>
<text x="250" y="126" font-family="{mono}" font-size="40" fill="{tx}">I&#8217;m <tspan fill="{ac}" font-weight="600">Lijuan Tang</tspan></text>
<text x="632" y="126" font-family="{mono}" font-size="19" fill="{mu}">/lee-jwen/</text>
<text x="250" y="166" font-family="{mono}" font-size="15" fill="{tx}">Backend &amp; AI Engineer &#183; LLM Inference Systems &#183; MSCS @ Northeastern</text>
<line x1="250" y1="205" x2="860" y2="205" stroke="{bd}"/>
<text x="250" y="240" font-family="{mono}" font-size="16" fill="{ac}">Open to 2027 New Grad &#183; SDE / AI Engineer &#183; US</text>
</svg>
'''

for name, c in THEMES.items():
    (A / f"hero-{name}.svg").write_text(TPL.format(mono=MONO, b64=b64, **c))
    print(f"wrote hero-{name}.svg")
