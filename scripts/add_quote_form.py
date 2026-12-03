#!/usr/bin/env python3
"""Add the LeadSmart quote form to every static page.

- The embed script goes just before </head>.
- The form iframe goes in a "Get a free quote" section just before the
  site footer. Blog pages pick both up from the page template when
  scripts/build_blog.py runs.
Safe to rerun: pages that already have the form are skipped.
"""
import glob, os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEAD = '''<script type="text/javascript">
var po_host=(("https:"==document.location.protocol)?"https://":"http://");
document.write(unescape("%3Cscript src='"+po_host+"leads.leadsmartinc.com/js/embed/embed.js?apikey=eb7353a561f876a7c03543787a0cd05ac8a926d3&affiliate_source=2janisnamore1&buttons=btn-success' type='text/javascript'%3E%3C/script%3E"));
</script>
'''
FORM = ('<section class="sec bg-tint quote-sec" id="quote" aria-labelledby="quote-h"><div class="wrap quote-in">'
        '<p class="eyebrow">Free quote</p><h2 id="quote-h">Get a free plumbing quote</h2>'
        '<p class="ans">Tell us what is going on and a local plumber will follow up with a price range. Need help now? Call <a href="tel:+18337102588" data-call="quote-form">(833) 710-2588</a>.</p>'
        '<div class="quote-frame"><iframe src="//leads.leadsmartinc.com/?api_key=eb7353a561f876a7c03543787a0cd05ac8a926d3&affiliate_source=2janisnamore1&funnel=4&category=1&step=1&buttons=btn-success" '
        'width="600" height="545" frameborder="0" title="Free plumbing quote request form" loading="lazy"></iframe></div>'
        '</div></section>')

pages = subprocess.run(["git", "ls-files", "*.html"], cwd=ROOT, capture_output=True, text=True).stdout.split()
pages = [p for p in pages if not p.startswith("_posts/")]
changed = 0
for p in pages:
    path = os.path.join(ROOT, p)
    s = open(path, encoding="utf-8").read()
    if "leads.leadsmartinc.com" in s:
        continue
    assert s.count("</head>") == 1 and s.count('<footer class="ftr">') == 1, p
    s = s.replace("</head>", HEAD + "</head>")
    s = s.replace('<footer class="ftr">', FORM + '<footer class="ftr">')
    open(path, "w", encoding="utf-8").write(s)
    changed += 1
print("added quote form to", changed, "pages")
