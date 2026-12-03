#!/usr/bin/env python3
"""Place the LeadSmart quote form across the static pages. Safe to rerun.

- Contact page: the form sits inline in the "Get a free plumbing quote"
  section, and the hero's second button scrolls to it.
- Every other page: a "Get Free Estimate" button opens the form in a
  pop-up (<dialog id="quote-modal">). The button replaces the hero's
  second button, or is added when there is none, and is also added to
  the sidebar call card where a page has one.
- Blog posts and the blog index get no form: scripts/build_blog.py strips
  the pop-up and the embed script from its template.
"""
import os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = "//leads.leadsmartinc.com/?api_key=eb7353a561f876a7c03543787a0cd05ac8a926d3&affiliate_source=2janisnamore1&funnel=4&category=1&step=1&buttons=btn-success"
HEAD = '''<script type="text/javascript">
var po_host=(("https:"==document.location.protocol)?"https://":"http://");
document.write(unescape("%3Cscript src='"+po_host+"leads.leadsmartinc.com/js/embed/embed.js?apikey=eb7353a561f876a7c03543787a0cd05ac8a926d3&affiliate_source=2janisnamore1&buttons=btn-success' type='text/javascript'%3E%3C/script%3E"));
</script>
'''
ARROW = '<svg class="i" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
BUTTON = f'<a class="btn btn-ol" href="/contact/#quote" data-quote>Get Free Estimate {ARROW}</a>'
SIDE_BUTTON = f'<a class="btn btn-ol side-quote" href="/contact/#quote" data-quote>Get Free Estimate {ARROW}</a>'
INLINE = ('<section class="sec bg-tint quote-sec" id="quote" aria-labelledby="quote-h"><div class="wrap quote-in">'
          '<p class="eyebrow">Free quote</p><h2 id="quote-h">Get a free plumbing quote</h2>'
          '<p class="ans">Tell us what is going on and a local plumber will follow up with a price range. Need help now? Call <a href="tel:+18337102588" data-call="quote-form">(833) 710-2588</a>.</p>'
          f'<div class="quote-frame"><iframe src="{SRC}" width="600" height="545" frameborder="0" title="Free plumbing quote request form" loading="lazy"></iframe></div>'
          '</div></section>')
MODAL = ('<dialog id="quote-modal" class="quote-modal" aria-labelledby="qm-h"><div class="qm-head">'
         '<h2 id="qm-h">Get a free estimate</h2><button type="button" class="qm-x" data-quote-close aria-label="Close">&times;</button></div>'
         f'<iframe data-src="{SRC}" width="600" height="545" frameborder="0" title="Free plumbing estimate request form"></iframe>'
         '<p class="qm-call">Prefer to talk? Call <a href="tel:+18337102588" data-call="quote-modal">(833) 710-2588</a></p></dialog>')
SECOND_BTN = re.compile(r'(<div class="hero-cta"><a class="btn btn-ac" href="tel:\+18337102588" data-call="hero">.*?</a>)(<a class="btn btn-ol"[^>]*>.*?</a>)?(</div>)', re.S)

pages = subprocess.run(["git", "ls-files", "*.html"], cwd=ROOT, capture_output=True, text=True).stdout.split()
for p in [p for p in pages if not p.startswith("_posts/")]:
    path = os.path.join(ROOT, p)
    s = o = open(path, encoding="utf-8").read()
    if "leads.leadsmartinc.com/js/embed" not in s:
        s = s.replace("</head>", HEAD + "</head>", 1)
    s = re.sub(r'<section class="sec bg-tint quote-sec" id="quote".*?</section>', "", s, flags=re.S)
    s = re.sub(r'<dialog id="quote-modal".*?</dialog>', "", s, flags=re.S)
    if p == "contact/index.html":
        s = s.replace('<footer class="ftr">', INLINE + '<footer class="ftr">', 1)
        s = SECOND_BTN.sub(lambda m: m.group(1) + f'<a class="btn btn-ol" href="#quote">Get Free Estimate {ARROW}</a>' + m.group(3), s, count=1)
    else:
        s = s.replace('<footer class="ftr">', MODAL + '<footer class="ftr">', 1)
        if "data-quote>" not in s.split('<div class="hero-cta">', 1)[-1].split("</div>", 1)[0]:
            s = SECOND_BTN.sub(lambda m: m.group(1) + BUTTON + m.group(3), s, count=1)
        if 'class="callcard"' in s and "side-quote" not in s:
            s = re.sub(r'(<a class="btn btn-ac" href="tel:\+18337102588" data-call="sidebar">.*?</a>)', lambda m: m.group(1) + SIDE_BUTTON, s, count=1, flags=re.S)
    if s != o:
        open(path, "w", encoding="utf-8").write(s)
    print(p, "| hero button:", s.count("data-quote>") - s.count("side-quote"), "| sidebar:", s.count("side-quote"), "| modal:", s.count('id="quote-modal"'), "| inline:", s.count('id="quote"'))
