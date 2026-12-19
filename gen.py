import os

OUT = "/tmp/claude-0/s/103734997974/scratchpad/newsite"

PAGES = [
    ("index.html", "home", "Home"),
    ("about.html", "about", "About"),
    ("work.html", "work", "Work"),
    ("services.html", "services", "Services"),
    ("process.html", "process", "Process"),
    ("pricing.html", "pricing", "Pricing"),
    ("contact.html", "contact", "Contact"),
]

WHATSAPP = "https://wa.me/2348159288468"
EMAIL = "ollytechhub@gmail.com"

ICON_OPEN = '<svg class="icon-open" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>'
ICON_CLOSE = '<svg class="icon-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="5" x2="19" y2="19"/><line x1="19" y1="5" x2="5" y2="19"/></svg>'
ICON_IMAGE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="M21 15l-5-5L5 21"/></svg>'
ICON_SUN = '<svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M4.2 4.2l1.6 1.6M18.2 18.2l1.6 1.6M2.5 12h2.2M19.3 12h2.2M4.2 19.8l1.6-1.6M18.2 5.8l1.6-1.6"/></svg>'
ICON_MOON = '<svg class="icon-moon" viewBox="0 0 24 24" fill="currentColor"><path d="M20.4 14.7A8.8 8.8 0 1 1 9.3 3.6a7 7 0 0 0 11.1 11.1z"/></svg>'

THEME_NOFLASH = """<script>(function(){try{var t=localStorage.getItem('ot-theme');if(!t){t=window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}document.documentElement.setAttribute('data-theme',t);}catch(e){}})();</script>
"""


def nav_links(current):
    out = []
    for href, slug, label in PAGES:
        current_attr = ' aria-current="page"' if slug == current else ""
        out.append(f'<a href="{href}"{current_attr}>{label}</a>')
    return "\n        ".join(out)


def header(current):
    return f"""  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="index.html" aria-label="OllyTech Hub — home">
        <span class="brand-mark" role="img" aria-label="OllyTech Hub"></span>
      </a>
      <nav class="nav-desktop" aria-label="Primary">
        {nav_links(current)}
      </nav>
      <a class="btn btn-primary btn-sm header-cta" href="contact.html">Start Your Project</a>
      <button class="theme-toggle" aria-label="Toggle dark mode">
        {ICON_MOON}
        {ICON_SUN}
      </button>
      <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-nav">
        {ICON_OPEN}
        {ICON_CLOSE}
      </button>
    </div>
    <nav class="nav-mobile" id="mobile-nav" aria-label="Primary mobile">
      {nav_links(current)}
    </nav>
  </header>"""


def footer():
    page_links = "\n          ".join(
        f'<a href="{href}">{label}</a>' for href, slug, label in PAGES
    )
    return f"""  <footer class="site-footer">
    <div class="footer-grid">
      <div>
        <span class="brand-mark footer-mark" role="img" aria-label="OllyTech Hub"></span>
        <p>Web design studio in Nigeria. We consult, build and integrate revenue infrastructure for growing businesses.</p>
      </div>
      <div>
        <div class="footer-heading">Pages</div>
        <div class="footer-links">
          {page_links}
        </div>
      </div>
      <div>
        <div class="footer-heading">Contact</div>
        <div class="footer-links">
          <a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp · +234 815 928 8468</a>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
        </div>
      </div>
      <div>
        <div class="footer-heading">Studio</div>
        <p>Founded by Hope Olamide. Based in Nigeria, working with clients internationally.</p>
      </div>
    </div>
    <div class="footer-bottom">&copy; 2026 OllyTech Hub. All rights reserved.</div>
  </footer>"""


def bg_video():
    return """  <div class="bg-video-layer" aria-hidden="true">
    <video autoplay muted loop playsinline preload="metadata" poster="assets/video/poster.jpg">
      <source src="assets/video/bg-video.mp4" type="video/mp4" />
    </video>
  </div>
  <div class="bg-scrim" aria-hidden="true"></div>"""


def page(filename, current, title, description, body, extra_head="", body_class=""):
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
{THEME_NOFLASH}<title>{title}</title>
<meta name="description" content="{description}" />
<link rel="canonical" href="https://ollytechhub.com/{filename}" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{description}" />
<meta property="og:type" content="website" />
<meta property="og:image" content="https://ollytechhub.com/assets/img/og-image.png" />
<meta property="og:url" content="https://ollytechhub.com/{filename}" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="theme-color" content="#0B0A09" />
<link rel="icon" href="assets/img/favicon.png" />
<link rel="apple-touch-icon" href="assets/img/favicon.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="anonymous" />
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="assets/css/style.css" />
{extra_head}<script type="application/ld+json">{{"@context":"https://schema.org","@type":"ProfessionalService","name":"OllyTech Hub","description":"Web design studio that consults, builds and integrates websites, online stores and custom platforms for Nigerian and international businesses.","areaServed":["Nigeria","Worldwide"],"email":"{EMAIL}","telephone":"+2348159288468","founder":{{"@type":"Person","name":"Hope Olamide"}}}}</script>
</head>
<body data-page="{current}" class="{body_class}">
{bg_video()}
{header(current)}
{body}
{footer()}
<script src="assets/js/main.js"></script>
</body>
</html>
"""
    with open(os.path.join(OUT, filename), "w") as f:
        f.write(html)


PILLARS = [
    ("01", "Consult", "We map how you actually sell — who buys, where they hesitate, what payment and follow-up look like today — before a single screen is designed.", False),
    ("02", "Design &amp; build", "The site, store or platform itself — fast, credible on a slow connection, and built so a first-time visitor trusts you enough to pay.", False),
    ("03", "Integrate", "Payments, WhatsApp, dashboards, bookings and portals wired into your day — so orders and leads land where you can see and act on them.", True),
]


def pillars_grid(heading_level="h3"):
    cards = []
    for n, title, body, hot in PILLARS:
        cls = "card card-hot reveal" if hot else "card reveal"
        cards.append(f"""          <article class="{cls}">
            <span class="card-index">{n}</span>
            <{heading_level}>{title}</{heading_level}>
            <p>{body}</p>
          </article>""")
    return "\n".join(cards)


def final_cta():
    return f"""      <section class="final-cta reveal">
        <div class="final-cta-glow" aria-hidden="true"></div>
        <div class="final-cta-inner">
          <h2>Let's make your business look as serious as it already is.</h2>
          <p>One message is enough to start. 70% to begin, 30% on delivery, scope fixed in writing.</p>
          <a class="btn btn-primary btn-lg" href="contact.html">Start Your Project</a>
          <div class="final-cta-links">
            <span>WhatsApp <a href="{WHATSAPP}" target="_blank" rel="noopener">+234 815 928 8468</a></span>
            <span>Email <a href="mailto:{EMAIL}">{EMAIL}</a></span>
          </div>
        </div>
      </section>"""


# ---------------- HOME ----------------
home_body = f"""  <main>
    <div class="container">
      <section class="hero">
        <div class="reveal">
          <span class="eyebrow-pill">Consult · Build · Integrate</span>
          <h1 class="display">Websites that close sales, take payments, and run the business.</h1>
          <p class="lede">We work with Nigerian and international business owners: first we study how you sell, then we design and build the site or store, then we wire it into WhatsApp, Paystack and your dashboards so it actually runs your operation.</p>
          <div class="cta-row">
            <a class="btn btn-primary btn-lg" href="contact.html">Start Your Project</a>
            <a class="btn btn-ghost btn-lg" href="work.html">See our work</a>
          </div>
        </div>
      </section>

      <section class="stats-strip reveal">
        <div><div class="stat-num">20+ businesses served</div><div class="stat-label">from first site to full platform</div></div>
        <div><div class="stat-num">4 live platforms</div><div class="stat-label">in production right now</div></div>
        <div><div class="stat-num">Nigeria &amp; international</div><div class="stat-label">clients across time zones</div></div>
        <div><div class="stat-num">Payments live in days</div><div class="stat-label">Paystack &amp; Flutterwave</div></div>
      </section>

      <section class="section problem-block">
        <div class="reveal" style="max-width:760px;">
          <span class="eyebrow">The problem</span>
          <p>Most businesses are not losing sales because the work is bad. They lose sales in forty DMs, a screenshot of an account number, and a customer who quietly decides not to risk it.</p>
          <p>No way to take payment. No record of who asked what. And often a pretty site that does nothing — no checkout, no lead capture, no dashboard. That is the gap between how good a business is and how legit it looks.</p>
        </div>
      </section>

      <section class="section">
        <div class="section-head reveal">
          <h2>How we work: three pillars</h2>
          <p>Every engagement runs through all three. That is what separates a website from revenue infrastructure.</p>
        </div>
        <div class="grid-3">
{pillars_grid("h3")}
        </div>
        <a class="btn btn-ghost btn-sm link-more reveal" href="services.html">See all services →</a>
      </section>

{final_cta()}
    </div>
  </main>"""

page(
    "index.html", "home",
    "OllyTech Hub — Websites that close sales, take payments, and run the business",
    "OllyTech Hub is a Nigerian web design studio. We consult, design and build, then integrate the site into how your business runs and gets paid — WhatsApp, Paystack, Flutterwave, dashboards, bookings and member portals.",
    home_body,
)

# ---------------- ABOUT ----------------
about_body = f"""  <main>
    <div class="container">
      <section class="about-grid">
        <div class="reveal">
          <div class="founder-frame">
            <img src="assets/img/founder.jpg" alt="Hope Olamide, founder of OllyTech Hub" width="800" height="1000" loading="lazy" />
          </div>
          <div class="founder-name">Hope Olamide<span class="founder-role">Founder, OllyTech Hub</span></div>
        </div>
        <div class="reveal">
          <span class="eyebrow">About</span>
          <h1 class="display-sm">I build websites that make businesses money, not just websites that look nice.</h1>
          <div class="about-copy">
            <p>I started OllyTech Hub because I kept seeing the same problem: good businesses, doing real work, losing sales simply because they didn't look trustworthy online. A brilliant tailor with no way to take orders without forty back-and-forth DMs. A real estate company that buyers hesitated to trust with a deposit.</p>
            <p>That gap — between how good a business actually is and how legit it looks online — is what I fix.</p>
            <p>I've built for small businesses just getting started and for international clients running full platforms with payments, dashboards and reseller systems. Whatever the scale, the standard doesn't change: fast, clean, and built to earn the customer's trust the moment they land on the page.</p>
            <p class="close">That's OllyTech Hub. That's the work.</p>
          </div>
          <div class="cta-row">
            <a class="btn btn-primary btn-lg" href="contact.html">Start Your Project</a>
            <a class="btn btn-ghost btn-lg" href="work.html">See our work</a>
          </div>
        </div>
      </section>
    </div>
  </main>"""

page(
    "about.html", "about",
    "About Hope Olamide — Founder, OllyTech Hub",
    "Why OllyTech Hub exists: closing the gap between how good a business is and how legit it looks online.",
    about_body,
)

# ---------------- WORK ----------------
def work_card(tag, name, meta_url, problem, built, result, link, img_src, img_alt, object_position="center"):
    style = f' style="object-position:{object_position};"' if object_position != "center" else ""
    shot = f'<img src="{img_src}" alt="{img_alt}" loading="lazy" width="480" height="300"{style} />'
    return f"""      <article class="work-card reveal">
        <div class="work-shot-wrap">
          <div class="browser-frame">
            <div class="browser-chrome">
              <span class="dot"></span><span class="dot"></span>
              <span class="url">{meta_url}</span>
            </div>
            <div class="browser-shot">
              {shot}
            </div>
          </div>
        </div>
        <div class="work-body">
          <div class="work-tag">{tag}</div>
          <h2>{name}</h2>
          <div class="work-facts">
            <p><strong>Problem:</strong> {problem}</p>
            <p><strong>Built:</strong> {built}</p>
            <p><strong>Result:</strong> {result}</p>
          </div>
          <a class="link-more" href="{link}" target="_blank" rel="noopener">Visit live site →</a>
        </div>
      </article>"""


work_cards = "\n\n".join([
    work_card(
        "E-commerce · Fashion", "AJ Stylez", "aj-stylez.vercel.app",
        "orders and measurements lived in DM threads, with no way to take payment.",
        "ready-to-wear shop with cart and checkout, a custom-made order flow that captures measurements, and bespoke consultation booking.",
        "checkout live, every order confirmed automatically over WhatsApp.",
        "https://aj-stylez.vercel.app",
        "assets/img/work-aj-stylez.jpg", "AJ Stylez brand logo", "center 40%",
    ),
    work_card(
        "Platform · International client", "LamyarSTV Player", "lamyarstvplayer.com/reseller",
        "activations, pricing questions and reseller credit were all handled by hand.",
        "clear pricing, device activation, an activation-status checker, and a reseller panel with credit calculator and dashboard.",
        "resellers self-serve; the owner stopped being the bottleneck.",
        "https://www.lamyarstvplayer.com",
        "assets/img/work-lamyarstv.jpg", "LamyarSTV brand logo", "center 68%",
    ),
    work_card(
        "Platform · Real estate", "Prime Estates", "prime-estates · listings",
        "plenty of browsers, no record of who was serious, and no visibility for the CEO.",
        "advanced property search, Naira mortgage calculator, agent profiles, WhatsApp lead capture, a CEO lead dashboard and an SEO blog.",
        "every enquiry lands in one dashboard the CEO checks daily.",
        "https://real-estate-delta-snowy.vercel.app",
        "assets/img/prime-estates.jpg", "Prime Estates property listing screenshot", "center",
    ),
    work_card(
        "Food &amp; beverage", "De Labubu's Taste", "delabubustaste.netlify.app",
        "no online presence for walk-in and delivery orders — word of mouth only.",
        "a clean, branded web presence introducing the restaurant and its delivery service.",
        "a live, findable presence for a growing food brand — full case study coming soon.",
        "https://delabubustaste.netlify.app",
        "assets/img/work-labubu.jpg", "De Labubu's Taste brand logo", "center 47%",
    ),
])

work_body = f"""  <main>
    <div class="container">
      <section class="section-narrow">
        <div class="reveal" style="max-width:720px;">
          <span class="eyebrow">Portfolio</span>
          <h1 class="display-sm">Selected work</h1>
          <p class="lede-sm">Four builds you can open right now — a fashion store, an international media platform, a real-estate lead engine, and a food brand's web presence.</p>
        </div>
        <div class="work-list">
{work_cards}
        </div>
      </section>

{final_cta()}
    </div>
  </main>"""

page(
    "work.html", "work",
    "Selected work — OllyTech Hub",
    "AJ Stylez, LamyarSTV Player, Prime Estates and De Labubu's Taste — four live builds by OllyTech Hub.",
    work_body,
)

# ---------------- SERVICES ----------------
INTEGRATIONS = [
    ("WhatsApp", "Orders, enquiries and confirmations routed straight to the phone you already run the business from."),
    ("Paystack", "Card and transfer payments in Naira, settled to your account, receipts handled."),
    ("Flutterwave", "Local and international payments when customers pay from abroad."),
    ("Owner dashboards", "Leads, orders and revenue in one screen — no spreadsheets to chase."),
    ("Bookings", "Consultations and appointments booked, confirmed and reminded automatically."),
    ("Member portals", "Logins, reseller panels and gated content for the people you serve repeatedly."),
]
REASONS = [
    ("Local payment know-how", "Paystack, Flutterwave and WhatsApp done properly for the Nigerian market — not bolted on afterwards."),
    ("Works internationally", "We already run a platform for an overseas client, across time zones and currencies."),
    ("Real live platforms", "Four builds in production you can open and use, not mockups in a folder."),
    ("Fast to launch", "Landing sites in about a week; business sites in two to three. Payments live in days."),
]

integrations_html = "\n".join(
    f'''          <div class="tile reveal">
            <h3>{name}</h3>
            <p>{body}</p>
          </div>''' for name, body in INTEGRATIONS
)
reasons_html = "\n".join(
    f'''          <div class="reason reveal">
            <h3>{title}</h3>
            <p>{body}</p>
          </div>''' for title, body in REASONS
)

services_body = f"""  <main>
    <div class="container">
      <section class="section-narrow">
        <div class="reveal" style="max-width:720px;">
          <span class="eyebrow">Services</span>
          <h1 class="display-sm">Consult. Build. Integrate.</h1>
          <p class="lede-sm">Every engagement runs through all three pillars. That is what separates a website from revenue infrastructure.</p>
        </div>
        <div class="grid-3">
{pillars_grid("h2")}
        </div>
      </section>

      <section class="section">
        <div class="section-head reveal"><h2>What we integrate</h2></div>
        <div class="grid-2">
{integrations_html}
        </div>
      </section>

      <section class="section">
        <div class="section-head reveal"><h2>Why OllyTech Hub</h2></div>
        <div class="grid-3">
{reasons_html}
        </div>
      </section>

{final_cta()}
    </div>
  </main>"""

page(
    "services.html", "services",
    "Services — OllyTech Hub",
    "Consult, design and build, integrate. Payments, WhatsApp, dashboards, bookings and member portals.",
    services_body,
)

# ---------------- PROCESS ----------------
STEPS = [
    ("STEP 01", "Consultation call", "One conversation about how you sell today and where the money leaks."),
    ("STEP 02", "Plan &amp; price", "Scope, timeline and a fixed number in writing. No surprise bills."),
    ("STEP 03", "Build", "Design shown first, then pages, payments and systems tested on real phones."),
    ("STEP 04", "Launch &amp; integrate", "Go live, wire in payments and WhatsApp, hand over, stay reachable."),
]
steps_html = "\n".join(
    f'''          <div class="step reveal">
            <div class="card-index">{n}</div>
            <h2>{title}</h2>
            <p>{body}</p>
          </div>''' for n, title, body in STEPS
)

process_body = f"""  <main>
    <div class="container">
      <section class="section-narrow">
        <div class="reveal" style="max-width:720px;">
          <span class="eyebrow">Process</span>
          <h1 class="display-sm">How a project runs</h1>
          <p class="lede-sm">Scope and price agreed in writing before work starts. You always know what happens next.</p>
        </div>
        <div class="steps-grid">
{steps_html}
        </div>
        <div class="payment-terms reveal">
          <h2>Payment terms</h2>
          <p><strong>70% to begin, 30% on delivery.</strong> Larger platforms are split across agreed milestones. Scope and price are fixed in writing before any work starts — no mid-project surprises.</p>
        </div>
      </section>

{final_cta()}
    </div>
  </main>"""

page(
    "process.html", "process",
    "Process — OllyTech Hub",
    "Consultation, plan and price, build, launch and integrate. 70% to begin, 30% on delivery.",
    process_body,
)

# ---------------- PRICING ----------------
TIERS = [
    ("Starter", "from &#8358;150,000", "One strong page for a business that needs to look credible immediately.",
     ["Consult call + copy direction", "Single-page build, mobile-first", "WhatsApp lead capture"],
     "Start here", False),
    ("Business site", "from &#8358;350,000", "5–6 pages: services, proof, about and contact — the full picture.",
     ["Full consult + structure plan", "Multi-page build + SEO setup", "Forms and WhatsApp integration"],
     "Get a quote", True),
    ("Online store", "from &#8358;650,000", "Sell and get paid on your own site instead of in your DMs.",
     ["Catalogue, cart and checkout", "Paystack / Flutterwave live", "Order dashboard + notifications"],
     "Build my store", False),
    ("Custom platform", "Scoped per project", "Reseller systems, dashboards, portals and bookings for how you actually operate.",
     ["Deep consult and system mapping", "Custom build and integrations", "Milestone payments"],
     "Talk it through", False),
]

def tier_card(name, price, body, items, cta, feature):
    cls = "tier tier-feature reveal" if feature else "tier reveal"
    btn_cls = "btn btn-primary btn-sm" if feature else "btn btn-ghost btn-sm"
    items_html = "\n".join(f"            <li>{i}</li>" for i in items)
    return f"""      <div class="{cls}">
        <div class="tier-name">{name}</div>
        <div class="tier-price">{price}</div>
        <p class="tier-body">{body}</p>
        <ul class="tier-items">
{items_html}
        </ul>
        <a class="{btn_cls}" href="contact.html">{cta}</a>
      </div>"""

tiers_html = "\n".join(tier_card(*t) for t in TIERS)

pricing_body = f"""  <main>
    <div class="container">
      <section class="section-narrow">
        <div class="reveal" style="max-width:720px;">
          <span class="eyebrow">Pricing</span>
          <h1 class="display-sm">Starting from</h1>
          <p class="lede-sm">All three pillars included in every tier. Your exact number comes with the plan, before any work begins — 70% to begin, 30% on delivery.</p>
        </div>
        <div class="tiers-grid">
{tiers_html}
        </div>
      </section>

{final_cta()}
    </div>
  </main>"""

page(
    "pricing.html", "pricing",
    "Pricing — OllyTech Hub",
    "Starting-from tiers: landing sites from ₦150,000, business sites from ₦350,000, stores from ₦650,000.",
    pricing_body,
)

# ---------------- CONTACT ----------------
contact_body = f"""  <main>
    <div class="container">
      <section class="section-narrow">
        <div class="reveal" style="max-width:720px;">
          <span class="eyebrow">Contact</span>
          <h1 class="display-sm">Tell us what you're building.</h1>
          <p class="lede-sm">Send one message about what you sell. You get a plan, a price, and a build that takes payment — usually live within weeks.</p>
        </div>

        <div class="contact-grid">
          <a href="{WHATSAPP}" target="_blank" rel="noopener" class="contact-tile featured reveal">
            <div class="tile-label">Fastest route</div>
            <div class="tile-value">WhatsApp</div>
            <div class="tile-sub">+234 815 928 8468</div>
          </a>
          <a href="mailto:{EMAIL}" class="contact-tile reveal">
            <div class="tile-label">Email</div>
            <div class="tile-value">{EMAIL}</div>
            <div class="tile-sub">Good for briefs and documents.</div>
          </a>
          <div class="contact-tile reveal">
            <div class="tile-label">Where we work</div>
            <p class="tile-sub" style="margin-top:12px;">Based in Nigeria, serving businesses nationwide and international clients across time zones.</p>
          </div>
        </div>

        <form class="contact-form reveal" data-contact-form action="https://formspree.io/f/mrpggwzq" method="POST">
          <h2>Or send it straight to our inbox</h2>
          <p>Fill this in and it lands by email — we reply within a few hours.</p>
          <input type="hidden" name="_subject" value="New project enquiry — OllyTech Hub website" />
          <div class="field">
            <label for="name">Your name</label>
            <input id="name" name="name" type="text" autocomplete="name" required />
          </div>
          <div class="field">
            <label for="email">Your email</label>
            <input id="email" name="email" type="email" autocomplete="email" required />
          </div>
          <div class="field">
            <label for="whatsapp">WhatsApp number (optional)</label>
            <input id="whatsapp" name="whatsapp" type="tel" autocomplete="tel" />
          </div>
          <div class="field">
            <label for="business">Business name</label>
            <input id="business" name="business" type="text" autocomplete="organization" />
          </div>
          <div class="field">
            <label for="message">What do you need?</label>
            <textarea id="message" name="message" required></textarea>
          </div>
          <button class="btn btn-primary btn-lg" type="submit">Send message</button>
          <div class="form-status" role="status" aria-live="polite"></div>
          <p class="form-note">Prefer WhatsApp? Message us directly at <a href="{WHATSAPP}" target="_blank" rel="noopener">+234 815 928 8468</a>.</p>
        </form>
      </section>
    </div>
  </main>"""

page(
    "contact.html", "contact",
    "Contact — OllyTech Hub",
    "Message OllyTech Hub on WhatsApp at +234 815 928 8468 or email ollytechhub@gmail.com.",
    contact_body,
)

# ---------------- 404 ----------------
error_body = f"""  <main>
    <div class="container">
      <div class="reveal" style="max-width:640px;">
        <div class="eyebrow">Error 404</div>
        <h1 class="display-sm">This page doesn't exist — but your project still can.</h1>
        <p class="lede-sm">The link is broken or the page moved. Head back to the studio, or just tell us what you're building and we'll take it from there.</p>
        <div class="cta-row">
          <a class="btn btn-primary btn-lg" href="index.html">Back to home</a>
          <a class="btn btn-ghost btn-lg" href="{WHATSAPP}" target="_blank" rel="noopener">Message us on WhatsApp</a>
        </div>
        <div class="error-links">
          <a href="work.html">Selected work</a>
          <a href="services.html">Services</a>
          <a href="pricing.html">Pricing</a>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
        </div>
      </div>
    </div>
  </main>"""

page(
    "404.html", "",
    "Page not found — OllyTech Hub",
    "That page doesn't exist. Head back to OllyTech Hub or message us on WhatsApp.",
    error_body,
    body_class="error-page",
)

print("done")
