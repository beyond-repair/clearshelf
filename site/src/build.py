import json, html, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
pub = root / "public"
tools = json.loads((root / "src/tools.json").read_text())
SITE = "https://adl-clearshelf.vercel.app"
CATS = ["Writing & editing","Design & images","PDF & files","Money & admin","Time & productivity","SEO & web","Email & newsletters"]
slug = lambda c: c.lower().replace(" & ","-").replace(" ","-")
e = html.escape
n = len(tools)

CSS = """*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;color:#1f2937;background:#fbfaf7;line-height:1.55}
.wrap{max-width:1080px;margin:0 auto;padding:0 18px}
header{background:#134e4a;color:#fff;padding:30px 0 26px;border-bottom:4px solid #f59e0b}
header .eyebrow{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#fcd34d;font-weight:700;margin-bottom:6px}
header h1{margin:0 0 8px;font-size:clamp(1.6rem,3.6vw,2.3rem);line-height:1.2}
header p{margin:0;color:#d1fae5;max-width:720px}
main{padding:22px 0 36px}
.disc{background:#fff8e7;border:1px solid #f59e0b;border-radius:8px;padding:10px 14px;font-size:.88rem;color:#7c2d12;margin:0 0 18px}
.controls{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-bottom:10px}
.controls input{flex:1 1 260px;padding:11px 13px;border:1px solid #94a3b8;border-radius:8px;font-size:1rem;background:#fff}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:18px}
.chip{border:1px solid #0f766e;background:#fff;color:#0f766e;border-radius:999px;padding:6px 13px;font-size:.9rem;cursor:pointer;font-weight:600}
.chip[aria-pressed=true]{background:#0f766e;color:#fff}
.count{font-size:.88rem;color:#475569;margin:0 0 14px}
section.cat{margin-bottom:30px}
h2{font-size:1.35rem;color:#134e4a;margin:0 0 12px;border-bottom:2px solid #e2e8f0;padding-bottom:6px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.tool{background:#fff;border:1px solid #d6d3d1;border-radius:10px;padding:14px 16px;display:flex;flex-direction:column;box-shadow:0 1px 2px rgba(15,23,42,.04)}
.tool h3{margin:0 0 6px;font-size:1.05rem}
.tool h3 a{color:#134e4a;text-decoration:none}
.tool h3 a:hover{text-decoration:underline}
.tool p{margin:0 0 10px;font-size:.92rem;color:#374151;flex:1}
.tag{align-self:flex-start;font-size:.72rem;font-weight:700;border-radius:999px;padding:2px 8px;margin-bottom:6px;letter-spacing:.03em;text-transform:uppercase}
.tag.own{background:#e0f2fe;color:#075985}
.tag.aff{background:#fef3c7;color:#92400e}
.go{font-size:.88rem;font-weight:600;color:#0f766e}
.panel{background:#fff;border:1px solid #d6d3d1;border-radius:10px;padding:18px 20px;margin:10px 0 26px}
.panel h2{border:0;padding:0}
.panel ul{margin:8px 0 0;padding-left:20px}
.cta{display:inline-block;background:#134e4a;color:#fff;text-decoration:none;font-weight:700;padding:10px 18px;border-radius:8px;margin-top:6px}
.cta:hover{background:#0b3b38}
[hidden]{display:none!important}
footer{border-top:1px solid #d6d3d1;padding:22px 0 32px;font-size:.88rem;color:#475569;background:#f4f4f1}
footer a{color:#134e4a;text-decoration:none;font-weight:600}
footer a:hover{text-decoration:underline}
.net{margin-bottom:10px;line-height:1.7}
"""

FOOT = """<footer>
  <div class="wrap">
    <div class="net">
      <strong>More from our network</strong> (also operated by Atomic Dream Labs):
      <a href="https://adl-q4taxkit.vercel.app/">Q4 Tax Kit</a> (free Q4 tax calculator + workbook) &middot;
      <a href="https://adl-onerealphoto.vercel.app/">OneRealPhoto</a> (Etsy photo-rule audit workbook) &middot;
      <a href="https://adl-shipsmoke.vercel.app/">ShipSmoke</a> (website smoke test) &middot;
      <a href="https://adl-emailpicks.vercel.app/">EmailPicks</a> (email marketing tools compared) &middot;
      <a href="https://adl-stackpicks.vercel.app/">StackPicks</a> (VPN plans compared) &middot;
      <a href="https://relicmarket.vercel.app/">RelicMarket</a> (collectibles marketplace)
    </div>
    <div>ClearShelf is operated by Atomic Dream Labs &bull; <a href="/about.html">About, disclosure &amp; privacy</a></div>
  </div>
</footer>"""

FAV = '<link rel="icon" href="/favicon.svg" type="image/svg+xml">'

sections = []
pos = 0
items_ld = []
for c in CATS:
    cards = []
    for t in [x for x in tools if x["c"] == c]:
        pos += 1
        items_ld.append({"@type":"ListItem","position":pos,"name":t["n"],"url":t["u"]})
        tag = ""
        rel = "noopener"
        if t.get("own"): tag = '<span class="tag own">Our network</span>'
        if t.get("aff"): tag = '<span class="tag aff">Affiliate link</span>'; rel = "sponsored nofollow noopener"
        text = (t["n"] + " " + t["d"] + " " + c).lower()
        cards.append(f'''      <article class="tool" data-text="{e(text)}">
        {tag}<h3><a href="{e(t["u"])}" rel="{rel}" target="_blank">{e(t["n"])}</a></h3>
        <p>{e(t["d"])}</p>
        <a class="go" href="{e(t["u"])}" rel="{rel}" target="_blank" aria-label="Open {e(t["n"])}">Open {e(t["n"])} &rarr;</a>
      </article>''')
    sections.append(f'''  <section class="cat" id="{slug(c)}" data-cat="{e(c)}">
    <h2>{e(c)}</h2>
    <div class="grid">
{chr(10).join(cards)}
    </div>
  </section>''')

chips = '<button class="chip" data-cat="" aria-pressed="true">All</button>' + "".join(
    f'<button class="chip" data-cat="{e(c)}" aria-pressed="false">{e(c)}</button>' for c in CATS)

desc = f"ClearShelf is a hand-picked directory of {n} online tools for freelancers, writers and solo creators: writing, design, PDF, invoicing, time tracking, SEO and email tools, grouped by job. Free to browse, no signup."
ld = {"@context":"https://schema.org","@type":"ItemList","name":"ClearShelf: free and freemium tools for freelancers and creators","numberOfItems":n,"itemListElement":items_ld}

index = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ClearShelf: Free Tools Directory for Freelancers, Writers &amp; Creators</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{SITE}/">
<meta property="og:site_name" content="ClearShelf">
<meta property="og:type" content="website">
<meta property="og:title" content="ClearShelf: Free Tools Directory for Freelancers, Writers &amp; Creators">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}/">
{FAV}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<header>
  <div class="wrap">
    <div class="eyebrow">Curated directory &bull; No signup</div>
    <h1>ClearShelf: free &amp; freemium tools for freelancers and creators</h1>
    <p>{n} online tools for writing, design, PDFs, invoicing, time tracking, SEO and email, grouped by the job you need done. Search or pick a category below.</p>
  </div>
</header>

<main class="wrap">
  <p class="disc"><strong>Disclosure:</strong> ClearShelf is operated by Atomic Dream Labs. Two entries (Q4 Tax Kit, ShipSmoke) are other Atomic Dream Labs sites and are labelled &ldquo;Our network&rdquo;. The Moosend link is an affiliate link, labelled &ldquo;Affiliate link&rdquo;; we may earn a commission if you sign up, at no extra cost to you. No tool pays for its position, and listings are not ranked or rated. <a href="/about.html">More</a></p>

  <div class="controls">
    <label for="q" hidden>Search tools</label>
    <input id="q" type="search" placeholder="Search tools, e.g. invoice, compress, grammar" autocomplete="off">
  </div>
  <div class="chips" role="group" aria-label="Filter by category">{chips}</div>
  <p class="count" id="count" aria-live="polite">Showing {n} of {n} tools</p>

{chr(10).join(sections)}
  <p id="none" hidden>No tools match. Try a shorter word or choose &ldquo;All&rdquo;.</p>

  <div class="panel">
    <h2>How tools are listed</h2>
    <ul>
      <li>Each tool is linked to its official website, which was checked on Dec 22, 2026.</li>
      <li>&ldquo;Free&rdquo; means the tool can be used without paying for basic use. Many tools have limits or paid upgrades; check the tool's own site for current terms.</li>
      <li>We do not publish ratings, reviews or usage numbers.</li>
    </ul>
  </div>

  <div class="panel">
    <h2>Before the Jan 15, 2027 tax deadline</h2>
    <p>If you freelance or sell online in the US, the Q4 2026 estimated tax payment is due Jan 15, 2027. Our free Q4 set-aside calculator estimates it in your browser, and the optional $9 Q4 Tax Kit workbook logs income, expenses and payments.</p>
    <a class="cta" href="https://adl-q4taxkit.vercel.app/">Open the free Q4 tax calculator &rarr;</a>
  </div>

  <div class="panel">
    <h2>For tool makers: featured placement</h2>
    <p>Placement on ClearShelf is free and not for sale at the moment. If that changes, any paid placement will be clearly labelled as sponsored. To suggest a free tool for the directory, email atomic.dream.labs&#64;gmail.com.</p>
  </div>
</main>

{FOOT}

<script>
(function(){{
  var q=document.getElementById('q'), chips=[].slice.call(document.querySelectorAll('.chip')),
      secs=[].slice.call(document.querySelectorAll('section.cat')), count=document.getElementById('count'),
      none=document.getElementById('none'), total={n}, cat='';
  function apply(){{
    var term=q.value.trim().toLowerCase(), shown=0;
    secs.forEach(function(s){{
      var vis=0, okCat=!cat||s.dataset.cat===cat;
      [].forEach.call(s.querySelectorAll('.tool'),function(t){{
        var ok=okCat && (!term || t.dataset.text.indexOf(term)>-1);
        t.hidden=!ok; if(ok){{vis++;shown++;}}
      }});
      s.hidden=vis===0;
    }});
    count.textContent='Showing '+shown+' of '+total+' tools';
    none.hidden=shown>0;
  }}
  q.addEventListener('input',apply);
  chips.forEach(function(b){{b.addEventListener('click',function(){{
    cat=b.dataset.cat; chips.forEach(function(x){{x.setAttribute('aria-pressed', x===b?'true':'false');}}); apply();
  }});}});
  var h=decodeURIComponent(location.hash.slice(1));
  if(h){{chips.forEach(function(b){{ if(b.textContent && b.dataset.cat && b.dataset.cat.toLowerCase().replace(/ & /g,'-').replace(/ /g,'-')===h) b.click(); }});}}
}})();
</script>
</body>
</html>
"""
(pub / "index.html").write_text(index)

about = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>About, Disclosure &amp; Privacy | ClearShelf</title>
<meta name="description" content="How ClearShelf picks and lists tools, its affiliate and ownership disclosures, and its privacy practices.">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{SITE}/about.html">
{FAV}
<style>{CSS}
.about{{max-width:760px}} .about a{{color:#134e4a}} .about h2{{margin-top:26px}}
</style>
</head>
<body>
<header><div class="wrap"><h1>About, Disclosure &amp; Privacy</h1><p><a href="/" style="color:#fcd34d">&larr; Back to the directory</a></p></div></header>
<main class="wrap about">
  <h2>What ClearShelf is</h2>
  <p>ClearShelf is a curated directory of {n} online tools that freelancers, writers and solo creators commonly use, grouped by job. It is operated by Atomic Dream Labs. Browsing is free and needs no signup.</p>
  <h2>How listings are chosen</h2>
  <p>Tools are listed by hand with a short factual description and a link to the tool's official site. Each link was checked on Dec 22, 2026. We have not independently tested every tool, and we do not publish ratings, reviews or usage statistics. Features and pricing change, so the tool's own website is the source to trust.</p>
  <h2>Disclosure</h2>
  <ul>
    <li><strong>Our network:</strong> the Q4 Tax Kit calculator and ShipSmoke entries are other websites operated by Atomic Dream Labs. They are labelled &ldquo;Our network&rdquo;.</li>
    <li><strong>Affiliate link:</strong> the Moosend entry uses an affiliate link, labelled &ldquo;Affiliate link&rdquo;. If you sign up through it, Atomic Dream Labs may earn a commission at no extra cost to you.</li>
    <li>No tool pays for placement or position. There are no paid or sponsored listings today; if that changes, they will be labelled as sponsored.</li>
  </ul>
  <h2>Privacy</h2>
  <p>ClearShelf has no accounts and no forms, and the search and filters run in your browser. When you follow a link to another website, that site's own privacy policy applies.</p>
  <h2>Trademarks</h2>
  <p>Tool names and trademarks belong to their owners. Listing a tool does not imply endorsement by its owner.</p>
  <h2>Suggest a tool</h2>
  <p>Email atomic.dream.labs&#64;gmail.com to suggest a free tool or report a broken link.</p>
</main>
{FOOT}
</body>
</html>
"""
(pub / "about.html").write_text(about)

(pub / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
(pub / "sitemap.xml").write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{SITE}/</loc><lastmod>2026-12-22</lastmod></url>
  <url><loc>{SITE}/about.html</loc><lastmod>2026-12-22</lastmod></url>
</urlset>
''')
(pub / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#134e4a"/><rect x="12" y="14" width="40" height="10" rx="3" fill="#f59e0b"/><rect x="12" y="28" width="40" height="10" rx="3" fill="#fcd34d"/><rect x="12" y="42" width="26" height="10" rx="3" fill="#d1fae5"/></svg>\n')
key = (root / "INDEXNOW_KEY.txt").read_text().strip()
(pub / f"{key}.txt").write_text(key)
print("built", n, "tools")
