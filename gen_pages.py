#!/usr/bin/env python3
"""
Generates every inner page of the v2 site into v2/ from one shared shell,
so navigation, preloader, footer and motion hooks stay identical everywhere.
"""
import pathlib, html

ROOT = pathlib.Path(__file__).parent
V2 = ROOT / "v2"

SHELL = """<!DOCTYPE html>
<html lang="en" data-theme="light" data-accent="emerald">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f5f7f3">
<link rel="icon" href="img/logo.png" type="image/png">
<link rel="stylesheet" href="assets/styles.css">
<script>try{{var p=JSON.parse(localStorage.getItem("bfwd.theme.v2")||localStorage.getItem("bfwd.theme")||"{{}}");var d=document.documentElement;var t=p.mode==="light"?"light":p.mode==="dark"?"dark":p.mode==="sand"?"sand":(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light");d.setAttribute("data-theme",t);if(p.accent)d.setAttribute("data-accent",p.accent);if(p.contrast)d.setAttribute("data-contrast",p.contrast);}}catch(e){{}}</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>

<div id="preloader" role="status" aria-live="polite" aria-label="Loading">
  <div class="pre__inner">
    <div class="pre__mark"><span class="pre__ring" aria-hidden="true"></span><img src="img/logo.png" alt="" width="160" height="160"></div>
    <div>
      <div class="pre__name">Balochistan <span>Forest</span> &amp; Wildlife</div>
      <div class="pre__sub" style="margin-top:.5rem">Guardian of forests · Since 1876</div>
    </div>
    <div class="pre__bar" aria-hidden="true"><i></i></div>
    <div class="pre__pct" aria-hidden="true">0%</div>
  </div>
</div>

<!--#HEADER-->

<main id="main">
{body}
</main>

<!--#FOOTER-->
<script src="assets/app.js" defer></script>
</body>
</html>
"""


def dhero(breadcrumb, title, lead, facts, img):
    fact_html = "".join(f'<span class="chip">{f}</span>' for f in facts)
    return f"""<section class="dhero">
  <div class="dhero__bg"><img src="img/{img}" alt=""></div>
  <div class="wrap-wide">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m9 6 6 6-6 6"/></svg><span>{breadcrumb}</span></nav>
    <h1>{title}</h1>
    <p>{lead}</p>
    <div class="dhero__facts">{fact_html}</div>
  </div>
</section>"""


def head2(kicker, num, title, lead, center=False):
    cls = "head2 head2--center" if center else "head2"
    return f"""<div class="{cls}">
  <span class="head2__kicker"><i>{num}</i> {kicker}</span>
  <h2>{title}</h2>
  <p>{lead}</p>
</div>"""


CTA = """<section class="section">
  <div class="wrap-wide">
    <div class="cta-band">
      <div class="cta-band__inner">
        <div>
          <h2 style="font-size:clamp(1.4rem,2.4vw,2rem)">{cta_title}</h2>
          <p>{cta_text}</p>
        </div>
        <div class="cta-band__actions">
          <a class="btn btn--light" href="{cta_href}">{cta_btn}</a>
          <a class="btn btn--outline-light" href="contact.html">Talk to the department</a>
        </div>
      </div>
    </div>
  </div>
</section>"""


def cta(title, text, btn, href):
    return CTA.format(cta_title=title, cta_text=text, cta_btn=btn, cta_href=href)


# ---------------------------------------------------------------- page bodies
PAGES = {}

# ============================== ABOUT =======================================
PAGES["about.html"] = dict(
    title="About the Department — Balochistan Forest &amp; Wildlife",
    desc="Story, mandate and structure of the Balochistan Forest & Wildlife Department since 1876.",
    body=dhero("About", "A department older than the province it serves",
               "Working in Balochistan since before independence — from juniper highlands to the Makran coast.",
               ["Est. 1876", "347,190 km² jurisdiction", "3 attached departments", "6 divisional formations"],
               "poster-juniper.jpg") + f"""
<section class="section">
  <div class="wrap-wide split" style="align-items:start">
    <div>
      {head2("Our story", "01", "Guardianship, measured in centuries", "Natural forests here include juniper, chilghoza, olive-pistacia, olive-acacia and tropical desert thorn, plus mangrove on the coast — each needing its own protection regime.")}
      <p class="lead" style="margin-top:1.1rem">The department's jurisdiction stretches from the juniper highlands of Ziarat and Kalat to the mangrove creeks of Makran — an area of more than 347,000 km², most of it arid, fragile and slow to recover.</p>
      <p style="margin-top:1rem;color:var(--muted)">Some junipers in Ziarat are estimated at 2,000–5,000 years old. They grow on high slopes with almost no rainfall, and they cannot be replaced within a human lifetime. That single fact shapes everything the department does: protect first, plant second, measure always.</p>
      <div class="grid g-3 stagger" style="margin-top:26px">
        <div class="about-card"><span class="num">01 · FORESTS</span><b>Forest ecosystems</b><p>Juniper, chilghoza, olive-pistacia, desert thorn and mangrove formations under provincial law.</p></div>
        <div class="about-card"><span class="num">02 · WILDLIFE</span><b>Protected areas</b><p>Three national parks, fourteen sanctuaries, seven game reserves and five Ramsar wetlands.</p></div>
        <div class="about-card"><span class="num">03 · SOIL</span><b>Land &amp; water</b><p>Watershed treatment, check dams and rangeland reseeding to slow desertification.</p></div>
      </div>
    </div>
    <div class="split__media" data-anim="right">
      <div class="media-frame media-frame--tall lift3d"><img src="img/ecotourism-hingol.jpg" alt="Hingol canyon" loading="lazy">
        <div class="media-badge"><b>44%</b><span>of Pakistan's landmass falls inside this department's care</span></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap-wide">
    {head2("Explore this section", "02", "Everything about the department", "Each area has its own page with the full details.", True)}
    <div class="pcards" style="margin-top:clamp(24px,3vw,36px)">
      <a class="pcard lift3d shine" href="vision.html" data-anim="up"><span class="pcard__halo"></span>
        <div class="pcard__top"><span class="chip">Mandate</span></div>
        <h3>Vision &amp; Mission</h3><p>The long-term goal, the working mission and the principles that guide field decisions.</p>
        <span class="pcard__cta">Open page <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
      <a class="pcard lift3d shine" href="organogram.html" data-anim="up"><span class="pcard__halo"></span>
        <div class="pcard__top"><span class="chip">Structure</span></div>
        <h3>Organogram</h3><p>From the minister through the secretariat to field formations — the full reporting line.</p>
        <span class="pcard__cta">Open page <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
      <a class="pcard lift3d shine" href="rules.html" data-anim="up"><span class="pcard__halo"></span>
        <div class="pcard__top"><span class="chip">Legal</span></div>
        <h3>Rules of Business</h3><p>Allocation of functions between the secretariat and attached departments, with downloads.</p>
        <span class="pcard__cta">Open page <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
      <a class="pcard lift3d shine" href="team.html" data-anim="up"><span class="pcard__halo"></span>
        <div class="pcard__top"><span class="chip">People</span></div>
        <h3>Our Team</h3><p>Leadership of the three wings and the divisional offices that deliver in the field.</p>
        <span class="pcard__cta">Open page <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
      <a class="pcard lift3d shine" href="achievements.html" data-anim="up"><span class="pcard__halo"></span>
        <div class="pcard__top"><span class="chip">Record</span></div>
        <h3>Achievements</h3><p>A decade of milestones, from UNESCO biosphere status to COP31.</p>
        <span class="pcard__cta">Open page <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
      <a class="pcard lift3d shine" href="departments.html" data-anim="up"><span class="pcard__halo"></span>
        <div class="pcard__top"><span class="chip">Wings</span></div>
        <h3>Attached Departments</h3><p>Forestry, Wildlife and Soil Conservation — what each one actually does.</p>
        <span class="pcard__cta">Open page <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
    </div>
  </div>
</section>
""" + cta("Work with the department", "Research access, partnerships and district coordination — reach the right wing directly.", "Contact us", "contact.html"),
)

# ============================== VISION =====================================
PAGES["vision.html"] = dict(
    title="Vision &amp; Mission — Balochistan Forest &amp; Wildlife",
    desc="The vision, mission, mandate and guiding principles of the department.",
    body=dhero("About / Vision &amp; Mission", "Vision, mission &amp; mandate",
               "A greener, more resilient Balochistan — with forests that hold their soil and water, and wildlife that recovers.",
               ["6 core functions", "Community-first", "Science-led"],
               "poster-rangeland.jpg") + f"""
<section class="section">
  <div class="wrap-wide">
    <div class="grid g-2" style="align-items:stretch">
      <article class="card lift3d" data-anim="left" style="padding:clamp(24px,3vw,40px)">
        <span class="head2__kicker"><i>◈</i> Vision</span>
        <h2 style="margin-top:16px;font-family:var(--font-display);font-weight:600;font-size:clamp(1.5rem,2.6vw,2.1rem)">A greener, resilient Balochistan</h2>
        <p class="lead" style="margin-top:.8rem">Forests and rangelands that hold their soil and water; wildlife populations that recover and thrive; and communities who benefit directly from the ecosystems they protect.</p>
      </article>
      <article class="card lift3d" data-anim="right" style="padding:clamp(24px,3vw,40px)">
        <span class="head2__kicker" style="background:var(--accent-soft);color:var(--accent)"><i style="background:var(--accent)">◈</i> Mission</span>
        <h2 style="margin-top:16px;font-family:var(--font-display);font-weight:600;font-size:clamp(1.5rem,2.6vw,2.1rem)">Protect, regenerate, involve</h2>
        <p class="lead" style="margin-top:.8rem">Protect remaining natural forests, expand plantations and nurseries, conserve flagship and endemic species, and involve local people through joint management and eco-tourism livelihoods.</p>
      </article>
    </div>

    <div style="margin-top:clamp(40px,6vw,76px)">
      {head2("Mandate", "01", "Functions of the department", "What the department is legally and administratively responsible for.")}
      <div class="acc" style="margin-top:24px">
        <details open><summary>Protection and management of forests<svg class="plus" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"/></svg></summary>
          <div class="acc__body"><p>Declaration, notification and management of reserved and protected forests; regulation of felling, grazing and encroachment; enforcement of the provincial forest law.</p></div></details>
        <details><summary>Wildlife conservation and protected areas<svg class="plus" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"/></svg></summary>
          <div class="acc__body"><p>Management of national parks, wildlife sanctuaries, game reserves and community game reserves under the Balochistan Wildlife Act 2014 and Wildlife Protection Rules 2015; anti-poaching operations and wildlife surveys.</p></div></details>
        <details><summary>Afforestation and nursery development<svg class="plus" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"/></svg></summary>
          <div class="acc__body"><p>Raising seedlings in departmental nurseries, block plantations, avenue plantations and distribution of saplings to farmers, schools and communities.</p></div></details>
        <details><summary>Soil conservation and watershed management<svg class="plus" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"/></svg></summary>
          <div class="acc__body"><p>Land treatment works — contour trenches, check dams, gully plugging and water-harvesting structures — to reduce erosion and recharge groundwater.</p></div></details>
        <details><summary>Climate change and carbon programmes<svg class="plus" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"/></svg></summary>
          <div class="acc__body"><p>Implementation of the <a href="programme-bcop.html" style="color:var(--brand);font-weight:600">Balochistan Carbon Offset Project</a>, participation in COP processes and integration of forest-based mitigation into provincial planning.</p></div></details>
        <details><summary>Research, monitoring and public information<svg class="plus" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"/></svg></summary>
          <div class="acc__body"><p>Forest inventories, wildlife censuses, growth and survival monitoring of plantations, and publication of the department's records through this portal.</p></div></details>
      </div>
    </div>

    <div style="margin-top:clamp(40px,6vw,76px)">
      {head2("Principles", "02", "How decisions are made", "Five working principles applied to every scheme, from a nursery bed to a national park boundary.")}
      <div class="grid g-3 stagger" style="margin-top:24px">
        <div class="card"><span class="chip">Protect first</span><h3 style="font-size:1.02rem;margin-top:.7rem">Existing beats new</h3><p class="small muted" style="margin-top:.35rem">A standing juniper stores centuries of carbon. Protecting it is cheaper and faster than planting a replacement.</p></div>
        <div class="card"><span class="chip">Water first</span><h3 style="font-size:1.02rem;margin-top:.7rem">Follow the catchment</h3><p class="small muted" style="margin-top:.35rem">Every plantation decision is checked against watershed function — where the water lands, and where it should stay.</p></div>
        <div class="card"><span class="chip">People first</span><h3 style="font-size:1.02rem;margin-top:.7rem">Guardians need a stake</h3><p class="small muted" style="margin-top:.35rem">Community reserves, sapling distribution and eco-tourism income turn protection into a livelihood.</p></div>
        <div class="card"><span class="chip">Evidence</span><h3 style="font-size:1.02rem;margin-top:.7rem">Count what you claim</h3><p class="small muted" style="margin-top:.35rem">Survival rates, not saplings distributed. Censuses, not anecdotes.</p></div>
        <div class="card"><span class="chip">Climate</span><h3 style="font-size:1.02rem;margin-top:.7rem">Mitigation and adaptation</h3><p class="small muted" style="margin-top:.35rem">Forests are both a carbon sink and a buffer against drought, flood and heat.</p></div>
        <div class="card"><span class="chip">Transparency</span><h3 style="font-size:1.02rem;margin-top:.7rem">Publish the record</h3><p class="small muted" style="margin-top:.35rem">Acts, policies, notifications and reports are published under <a href="downloads.html" style="color:var(--brand);font-weight:600">Downloads</a>.</p></div>
      </div>
    </div>
  </div>
</section>
""" + cta("Read the legal framework", "The Wildlife Act 2014, the Protection Rules 2015 and the Rules of Business are published in full.", "Open downloads", "downloads.html"),
)

# ============================== ORGANOGRAM =================================
def org_node(title, sub, cls=""):
    c = "org-node " + cls
    return f'<div class="{c}">{title}<small>{sub}</small></div>'

PAGES["organogram.html"] = dict(
    title="Organogram — Balochistan Forest &amp; Wildlife",
    desc="The organisational structure of the department, from the minister to field formations.",
    body=dhero("About / Organogram", "Organogram",
               "A simplified view of the reporting lines — from ministerial level through the secretariat to the field.",
               ["5 tiers", "3 attached departments", "6 divisions"],
               "poster-markhor.jpg") + f"""
<section class="section">
  <div class="wrap-wide">
    <div class="card" data-anim="up" style="padding:clamp(22px,4vw,48px);overflow-x:auto">
      <div class="org-chart" style="min-width:640px">
        {org_node("Minister for Forests &amp; Wildlife", "Government of Balochistan")}
        <span class="org-line"></span>
        {org_node("Secretary, Forest &amp; Wildlife", "Administrative head of the department", "org-node--top")}
        <span class="org-line"></span>
        <div class="org-row">
          {org_node("Chief Conservator of Forests", "Forestry Wing")}
          {org_node("Conservator of Wildlife", "Wildlife Wing")}
          {org_node("Director Soil Conservation", "Soil Wing")}
        </div>
        <span class="org-line"></span>
        <div class="org-row">
          {org_node("Divisional Forest Officers", "Kalat · Makran · Zhob · Loralai · Quetta · Ziarat")}
          {org_node("Wildlife Wardens", "Parks, sanctuaries, marine")}
          {org_node("District Offices", "Field implementation")}
        </div>
        <span class="org-line"></span>
        <div class="org-row">
          {org_node("Range Officers", "Beat-level protection")}
          {org_node("Foresters &amp; Guards", "Patrols, nurseries, plantation")}
          {org_node("Wildlife Watchers", "Census, anti-poaching")}
        </div>
      </div>
    </div>

    <div style="margin-top:clamp(34px,5vw,64px)">
      {head2("Responsibilities", "01", "Who does what", "Each tier has a defined function under the Rules of Business.")}
      <div class="tablewrap" style="margin-top:22px">
        <table class="tbl">
          <thead><tr><th>Tier</th><th>Position</th><th>Core responsibility</th></tr></thead>
          <tbody>
            <tr><td>Political</td><td><b>Minister</b></td><td>Policy direction and accountability to the provincial assembly</td></tr>
            <tr><td>Administrative</td><td><b>Secretary</b></td><td>Departmental administration, budget and inter-departmental coordination</td></tr>
            <tr><td>Technical</td><td><b>Chief Conservator / Conservator</b></td><td>Technical sanction, working plans and professional oversight of the wings</td></tr>
            <tr><td>Divisional</td><td><b>DFO / Wildlife Warden</b></td><td>Implementation, permits, enforcement and district coordination</td></tr>
            <tr><td>Field</td><td><b>Range Officer / Forester / Guard</b></td><td>Patrols, nursery operations, plantation survival, wildlife monitoring</td></tr>
          </tbody>
        </table>
      </div>
      <div style="display:flex;gap:.7rem;flex-wrap:wrap;margin-top:22px">
        <a class="btn btn--ghost" href="team.html">Meet the leadership</a>
        <a class="btn btn--ghost" href="rules.html">Read the Rules of Business</a>
      </div>
    </div>
  </div>
</section>
""" + cta("Need an official contact?", "Divisional offices handle local permits, plantation matters and wildlife incidents.", "Contact directory", "contact.html"),
)

# ============================== RULES ======================================
PAGES["rules.html"] = dict(
    title="Rules of Business — Balochistan Forest &amp; Wildlife",
    desc="Allocation of functions between the secretariat and attached departments, with downloads.",
    body=dhero("About / Rules of Business", "Rules of business",
               "The administrative framework that defines how the department is organised and how decisions are taken.",
               ["Secretariat", "Attached departments", "Field formations"],
               "hero-documents.jpg") + f"""
<section class="section">
  <div class="wrap-side" style="display:grid;grid-template-columns:260px 1fr;gap:clamp(24px,4vw,56px);align-items:start" >
    <div>
      <nav class="toc" aria-label="On this page">
        <a href="rules.html#allocation">Allocation of functions</a>
        <a href="rules.html#secretariat">Secretariat</a>
        <a href="rules.html#attached">Attached departments</a>
        <a href="rules.html#delegation">Delegation of powers</a>
        <a href="rules.html#downloads">Downloads</a>
      </nav>
    </div>
    <div>
      <div id="allocation">
        {head2("Framework", "01", "Allocation of functions", "The Rules of Business divide the department's work between the secretariat (policy, budget, administration) and the attached departments (technical execution).")}
      </div>

      <div id="secretariat" style="margin-top:clamp(28px,4vw,48px)">
        <h3 style="font-family:var(--font-display);font-weight:600;font-size:1.3rem">Secretariat functions</h3>
        <div class="dl" style="margin-top:16px">
          <div class="dl__row"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6 3h9l4 4v14H6z"/></svg></span><span><b>Policy and legislation</b><small>Drafting, vetting and processing of provincial policy and law</small></span></div>
          <div class="dl__row"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 19V5M4 19h16"/><path d="M8 15V9M12 15V6M16 15v-4"/></svg></span><span><b>Budget and development portfolio</b><small>PSDP schemes, releases and expenditure control</small></span></div>
          <div class="dl__row"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/></svg></span><span><b>Establishment and personnel</b><small>Recruitment, postings and departmental discipline</small></span></div>
        </div>
      </div>

      <div id="attached" style="margin-top:clamp(28px,4vw,48px)">
        <h3 style="font-family:var(--font-display);font-weight:600;font-size:1.3rem">Attached department functions</h3>
        <div class="grid g-3" style="margin-top:16px">
          <div class="card"><span class="chip">Forestry</span><p class="small muted" style="margin-top:.6rem">Technical sanction of working plans, nursery and plantation operations, forest protection.</p><a class="link-arrow" style="margin-top:.7rem" href="dept-forestry.html">Open wing</a></div>
          <div class="card"><span class="chip">Wildlife</span><p class="small muted" style="margin-top:.6rem">Protected-area management, wildlife surveys, anti-poaching and permits.</p><a class="link-arrow" style="margin-top:.7rem" href="dept-wildlife.html">Open wing</a></div>
          <div class="card"><span class="chip">Soil</span><p class="small muted" style="margin-top:.6rem">Watershed treatment design, works execution and rangeland development.</p><a class="link-arrow" style="margin-top:.7rem" href="dept-soil.html">Open wing</a></div>
        </div>
      </div>

      <div id="delegation" style="margin-top:clamp(28px,4vw,48px)">
        <h3 style="font-family:var(--font-display);font-weight:600;font-size:1.3rem">Delegation of financial powers</h3>
        <div class="tablewrap" style="margin-top:16px">
          <table class="tbl">
            <thead><tr><th>Authority</th><th>Sanction limit (illustrative)</th><th>Matters</th></tr></thead>
            <tbody>
              <tr><td><b>Secretary</b></td><td>Full departmental budget</td><td>Policy, new schemes, foreign-funded projects</td></tr>
              <tr><td><b>Chief Conservator</b></td><td>Up to scheme ceiling</td><td>Technical sanction, working plans</td></tr>
              <tr><td><b>Conservator</b></td><td>Divisional ceiling</td><td>Works approval, contract awards</td></tr>
              <tr><td><b>DFO / Warden</b></td><td>Local ceiling</td><td>Field works, permits and enforcement</td></tr>
            </tbody>
          </table>
        </div>
        <p class="tiny muted" style="margin-top:10px">Limits shown are illustrative for this redesign; refer to the official notification.</p>
      </div>

      <div id="downloads" style="margin-top:clamp(28px,4vw,48px)">
        <h3 style="font-family:var(--font-display);font-weight:600;font-size:1.3rem">Download the framework</h3>
        <div class="dl" style="margin-top:16px">
          <a class="dl__row" href="downloads/rules-of-business.pdf" download><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Rules of Business — Forest &amp; Wildlife Department</b><small>PDF · Administrative allocation of functions</small></span><span class="chip">Download</span></a>
          <a class="dl__row" href="downloads/wildlife-act-2014.pdf" download><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Balochistan Wildlife Act 2014</b><small>PDF · Primary legislation</small></span><span class="chip">Download</span></a>
          <a class="dl__row" href="downloads/wildlife-rules-2015.pdf" download><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Wildlife Protection Rules 2015</b><small>PDF · Operational rules</small></span><span class="chip">Download</span></a>
        </div>
      </div>
    </div>
  </div>
</section>
""" + cta("See the structure", "Read the organogram alongside the rules to understand reporting lines.", "Open organogram", "organogram.html"),
)

# ============================== TEAM =======================================
def person(initials, name, role):
    return f'<div class="person"><div class="person__ph">{initials}</div><b>{name}</b><span>{role}</span></div>'

PAGES["team.html"] = dict(
    title="Our Team — Balochistan Forest &amp; Wildlife",
    desc="Leadership of the three wings and the divisional offices of the department.",
    body=dhero("About / Our Team", "Our team",
               "The officers and field formations who deliver protection, plantation and conservation across Balochistan.",
               ["3 wings", "6 divisions", "1,000+ field staff"],
               "forestry-nursery.jpg") + f"""
<section class="section">
  <div class="wrap-wide">
    {head2("Leadership", "01", "Secretariat &amp; wings", "Profiles are placeholders in this redesign — the layout supports official names, photographs and designations.", True)}
    <div class="grid g-4 stagger" style="margin-top:32px">
      {person("SE", "Secretary", "Forest &amp; Wildlife Department")}
      {person("CC", "Chief Conservator", "Forestry Wing")}
      {person("CW", "Conservator", "Wildlife Wing")}
      {person("DS", "Director", "Soil Conservation")}
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap-wide">
    {head2("Field formations", "02", "Divisional offices", "Each division is led by a Divisional Forest Officer supported by range officers, foresters and wildlife staff.")}
    <div class="grid g-3 stagger" style="margin-top:28px">
      <div class="card lift3d"><span class="chip">Quetta</span><h3 style="margin-top:.8rem;font-size:1.05rem">Quetta Division</h3><p class="small muted" style="margin-top:.4rem">Hazarganji-Chiltan, Zarghun, Takatu and urban forestry around the provincial capital.</p></div>
      <div class="card lift3d"><span class="chip">Ziarat</span><h3 style="margin-top:.8rem;font-size:1.05rem">Ziarat Division</h3><p class="small muted" style="margin-top:.4rem">Custodian of the juniper biosphere reserve and the associated watersheds.</p></div>
      <div class="card lift3d"><span class="chip">Kalat</span><h3 style="margin-top:.8rem;font-size:1.05rem">Kalat Division</h3><p class="small muted" style="margin-top:.4rem">Harboi juniper, highland rangelands and community plantations.</p></div>
      <div class="card lift3d"><span class="chip">Makran</span><h3 style="margin-top:.8rem;font-size:1.05rem">Makran Division</h3><p class="small muted" style="margin-top:.4rem">Coastal mangroves, Hingol National Park and marine protected areas.</p></div>
      <div class="card lift3d"><span class="chip">Zhob</span><h3 style="margin-top:.8rem;font-size:1.05rem">Zhob Division</h3><p class="small muted" style="margin-top:.4rem">Chilghoza pine, olive-pistacia woodlands and watershed treatment.</p></div>
      <div class="card lift3d"><span class="chip">Loralai</span><h3 style="margin-top:.8rem;font-size:1.05rem">Loralai Division</h3><p class="small muted" style="margin-top:.4rem">Rangeland reseeding, farm forestry and nursery networks.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap-wide">
    {head2("Join us", "03", "Careers in the field", "Forest guards, wildlife watchers and technical posts are advertised through the provincial public service commission.")}
    <div class="grid g-3 stagger" style="margin-top:26px">
      <div class="card"><span class="chip">Field</span><h3 style="font-size:1.02rem;margin-top:.7rem">Forest Guard</h3><p class="small muted" style="margin-top:.3rem">Protection, nursery and plantation operations at beat level.</p></div>
      <div class="card"><span class="chip">Wildlife</span><h3 style="font-size:1.02rem;margin-top:.7rem">Wildlife Watcher</h3><p class="small muted" style="margin-top:.3rem">Census, patrols and community engagement inside protected areas.</p></div>
      <div class="card"><span class="chip">Technical</span><h3 style="font-size:1.02rem;margin-top:.7rem">Soil Conservation Assistant</h3><p class="small muted" style="margin-top:.3rem">Watershed works, survey and site supervision.</p></div>
    </div>
    <a class="btn" style="margin-top:26px" href="jobs.html">See open vacancies</a>
  </div>
</section>
""" + cta("Work with us", "Partnerships, research access and district coordination — reach the right wing.", "Contact the department", "contact.html"),
)

# ============================== ACHIEVEMENTS ===============================
def tl(when, title, text):
    return f'<div class="tl"><time>{when}</time><b>{title}</b><p>{text}</p></div>'

PAGES["achievements.html"] = dict(
    title="Achievements — Balochistan Forest &amp; Wildlife",
    desc="Milestones of the department, from UNESCO biosphere status to COP31 participation.",
    body=dhero("About / Achievements", "Achievements &amp; milestones",
               "A record of what has changed on the ground — and what it took to change it.",
               ["UNESCO 2013", "Policy 2020", "COP31 2026"],
               "poster-hingol.jpg") + f"""
<section class="section">
  <div class="wrap-wide grid" style="grid-template-columns:1.1fr .9fr;gap:clamp(28px,5vw,64px);align-items:start">
    <div>
      {head2("Timeline", "01", "A decade of milestones", "Each entry links to the programme or document behind it.")}
      <div class="timeline" style="margin-top:28px">
        {tl("2013", "Ziarat declared a UNESCO biosphere reserve", "Recognition of the world's second-largest juniper forest and its management model.")}
        {tl("2014", "Balochistan Wildlife Act enacted", "A modern statutory basis for protected areas, species protection and enforcement.")}
        {tl("2015", "Wildlife Protection Rules notified", "Operational rules that made the Act enforceable in the field.")}
        {tl("2020", "Balochistan Wildlife Conservation Policy", "A policy framework for protected areas, community reserves and marine conservation.")}
        {tl("2021", "Wildlife Wing notified as an attached department", "Strengthened institutional capacity and a dedicated budget line.")}
        {tl("2021", "First marine protected area declared", "Astola Island — Pakistan's first MPA, on the Makran coast.")}
        {tl("2026", "Draft Rangeland Policy 2026–2035 validated", "A decade-long framework for rangeland restoration and pastoral livelihoods.")}
        {tl("2026", "Balochistan Carbon Offset Project presented at COP31", "Provincial climate resilience work shown on the international stage in Antalya.")}
      </div>
    </div>
    <div>
      <div class="facts" data-anim="up" style="grid-template-columns:1fr">
        <div><b><span data-count="3">3</span></b><span>National parks under management</span></div>
        <div><b><span data-count="110000">110,000</span> <small style="font-size:.5em;color:var(--muted)">ha</small></b><span>Juniper forest secured</span></div>
        <div><b><span data-count="5">5</span></b><span>Ramsar wetlands notified</span></div>
        <div><b><span data-count="800">800</span>+</b><span>Chiltan markhor reported</span></div>
      </div>
      <div class="card" style="margin-top:18px">
        <span class="chip chip--accent">Flagship</span>
        <h3 style="margin-top:.8rem;font-size:1.05rem">Chiltan markhor recovery</h3>
        <p class="small muted" style="margin-top:.4rem">Established in 1980 to protect a species found nowhere else, Hazarganji-Chiltan now reports more than 800 markhor — one of the clearest conservation successes in the province.</p>
        <a class="link-arrow" style="margin-top:.8rem" href="dept-wildlife.html">Wildlife wing</a>
      </div>
    </div>
  </div>
</section>
""" + cta("Read the record yourself", "Policies, reports and notifications are published in the document library.", "Open downloads", "downloads.html"),
)

# ============================== DEPARTMENTS ================================
def wing(num, key, title, lead, points, img, link, page):
    lis = "".join(f'<li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span>{p}</span></li>' for p in points)
    return f"""<section class="section" id="{key}">
  <div class="wrap-wide split {'split--rev' if num in ('02','04') else ''}">
    <div data-anim="{'right' if num in ('02','04') else 'left'}">
      <span class="head2__kicker"><i>{num}</i> {title}</span>
      <h2 style="margin-top:16px;font-family:var(--font-display);font-weight:600;font-size:clamp(1.7rem,3vw,2.5rem)">{lead}</h2>
      <ul class="checklist">{lis}</ul>
      <div style="display:flex;gap:.7rem;flex-wrap:wrap;margin-top:1.6rem">
        <a class="btn" href="{page}">Open {title} page</a>
        <a class="btn btn--ghost" href="{link}">Related resources</a>
      </div>
    </div>
    <div class="split__media" data-anim="{'left' if num in ('02','04') else 'right'}">
      <div class="media-frame lift3d"><img src="img/{img}" alt="" loading="lazy"></div>
    </div>
  </div>
</section>"""

PAGES["departments.html"] = dict(
    title="Departments &amp; Programmes — Balochistan Forest &amp; Wildlife",
    desc="Forestry Wing, Wildlife Wing and Soil Conservation, plus the protected-area register and development programmes.",
    body=dhero("Departments", "Departments &amp; programmes",
               "Three attached departments deliver the mandate in the field. Together they manage forests, wildlife and the soil that holds both.",
               ["Forestry", "Wildlife", "Soil Conservation", "Climate"],
               "poster-rangeland.jpg") + wing("01", "forestry", "Forestry Wing",
        "Planting, protecting, policing the forest",
        ["Nurseries raising millions of indigenous seedlings each year.",
         "Block, avenue and farm plantations, plus free sapling distribution.",
         "Protection of reserved and protected forests with field check posts."],
        "forestry-nursery.jpg", "resources.html#juniper", "dept-forestry.html") + wing("02", "wildlife", "Wildlife Wing",
        "Guardians of the rare and endemic",
        ["Three national parks, 14 sanctuaries and 7 game reserves.",
         "Pakistan's first marine protected area at Astola Island.",
         "Anti-poaching operations, census and community game reserves."],
        "wildlife-markhor.jpg", "dept-wildlife.html", "dept-wildlife.html") + wing("03", "soil", "Soil Conservation",
        "Holding a dry land in place",
        ["Contour trenches, check dams and gully plugs in every division.",
         "Rangeland reseeding and rotational grazing pilots.",
         "Watershed treatment that recharges springs and wells."],
        "rangeland-pastoral.jpg", "resources.html#watershed", "dept-soil.html") + f"""
<section class="section section--alt" id="protected">
  <div class="wrap-wide">
    {head2("Register", "04", "The protected-area network", "Legal designation, district and headline species for the province's protected areas. Filter to narrow it down.")}
    <div class="fchips" data-filter-group="self" style="margin-top:20px">
      <button type="button" data-filter="all" aria-pressed="true">All</button>
      <button type="button" data-filter="park" aria-pressed="false">National parks</button>
      <button type="button" data-filter="sanctuary" aria-pressed="false">Sanctuaries</button>
      <button type="button" data-filter="reserve" aria-pressed="false">Game reserves</button>
      <button type="button" data-filter="wetland" aria-pressed="false">Ramsar wetlands</button>
    </div>
    <div class="tablewrap" style="margin-top:18px">
      <table class="tbl">
        <thead><tr><th>Name</th><th>Type</th><th>District</th><th>Area</th><th>Notable species</th></tr></thead>
        <tbody>
          <tr data-cat="park"><td><b>Hingol</b></td><td>National Park</td><td>Lasbela · Awaran · Gwadar</td><td>619,043 ha</td><td>Marsh crocodile, ibex, urial, chinkara</td></tr>
          <tr data-cat="park"><td><b>Hazarganji-Chiltan</b></td><td>National Park</td><td>Quetta · Mastung</td><td>27,421 ha</td><td>Chiltan markhor, urial, leopard</td></tr>
          <tr data-cat="park wetland"><td><b>Ziarat Juniper</b></td><td>National Park · Biosphere</td><td>Ziarat</td><td>~110,000 ha</td><td>Juniperus excelsa, black bear, markhor</td></tr>
          <tr data-cat="wetland"><td><b>Astola Island</b></td><td>Marine Protected Area · Ramsar</td><td>Gwadar</td><td>—</td><td>Marine turtles, seabirds, corals</td></tr>
          <tr data-cat="wetland"><td><b>Miani Hor</b></td><td>Ramsar wetland</td><td>Lasbela</td><td>—</td><td>Mangroves, dolphins, migratory birds</td></tr>
          <tr data-cat="wetland"><td><b>Hub Dam</b></td><td>Ramsar wetland</td><td>Lasbela · Karachi</td><td>—</td><td>Waterfowl, crocodile</td></tr>
          <tr data-cat="sanctuary"><td><b>Zawarkhan</b></td><td>Wildlife sanctuary</td><td>Chagai</td><td>—</td><td>Houbara bustard, chinkara</td></tr>
          <tr data-cat="reserve"><td><b>Kachau</b></td><td>Game reserve</td><td>Lasbela</td><td>—</td><td>Markhor, urial</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="section" id="programmes">
  <div class="wrap-wide">
    {head2("Programmes", "05", "Active development portfolio", "Public-sector development schemes and donor-supported initiatives currently under implementation.", True)}
    <div class="grid g-3 stagger" style="margin-top:28px">
      <a class="card lift3d shine" href="programme-tbttp.html"><span class="chip">PSDP</span><h3 style="margin-top:.9rem;font-size:1.1rem">Upscaling Green Pakistan Programme</h3><p class="small muted" style="margin-top:.5rem">TBTTP forestry component — plantation, nursery and protection works across all divisions.</p><span class="pcard__cta">Details <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
      <a class="card lift3d shine" href="programme-juniper.html"><span class="chip">JUNIPER</span><h3 style="margin-top:.9rem;font-size:1.1rem">Multi-Sectoral Juniper Conservation</h3><p class="small muted" style="margin-top:.5rem">Rs 493.166 million across Ziarat, Quetta, Loralai, Pishin and Sibi over seven years.</p><span class="pcard__cta">Details <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
      <a class="card lift3d shine" href="programme-bcop.html"><span class="chip chip--accent">CLIMATE</span><h3 style="margin-top:.9rem;font-size:1.1rem">Balochistan Carbon Offset Project</h3><p class="small muted" style="margin-top:.5rem">Provincial carbon accounting capacity and COP31 participation.</p><span class="pcard__cta">Details <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
    </div>
  </div>
</section>
""" + cta("Open the full portfolio", "Every programme has its own page with objectives, targets and downloads.", "Development portfolio", "portfolio.html"),
)

# ============================== WING PAGES =================================
PAGES["dept-forestry.html"] = dict(
    title="Forestry Wing — Balochistan Forest &amp; Wildlife",
    desc="Nurseries, plantations, protection and the TBTTP afforestation drive.",
    body=dhero("Departments / Forestry Wing", "Forestry Wing",
               "The wing that raises the nurseries, runs the plantation campaigns and enforces the provincial forest law.",
               ["Nurseries", "Reforestation", "Protection"],
               "forestry-nursery.jpg") + f"""
<section class="section">
  <div class="wrap-wide">
    <div class="facts" data-anim="up">
      <div><b data-count="6">6</b><span>Forest types managed</span></div>
      <div><b data-count="18.4">18.4</b><span>Million saplings / yr</span></div>
      <div><b data-count="75">75</b><span>Forest &amp; range formations</span></div>
      <div><b data-count="5">5</b><span>Juniper districts</span></div>
    </div>

    <div class="grid g-2" style="margin-top:clamp(30px,4vw,54px);align-items:start">
      <div>
        {head2("What we do", "01", "From seed to standing forest", "Four workstreams, sequenced by season and by watershed.")}
        <div class="acc" style="margin-top:22px">
          <details open><summary>Nursery development<svg class="plus" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"/></svg></summary>
            <div class="acc__body"><p>Departmental nurseries raise juniper, chilghoza, olive, pistacia, acacia, tamarix and indigenous shrubs. Seed is collected locally, stratified, and raised in poly-tubes or beds before field planting.</p></div></details>
          <details><summary>Plantation and reforestation<svg class="plus" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"/></svg></summary>
            <div class="acc__body"><p>Block plantations on departmental land, avenue planting along roads, and farm forestry with private landowners. Survival monitoring is recorded per site.</p></div></details>
          <details><summary>Forest protection<svg class="plus" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"/></svg></summary>
            <div class="acc__body"><p>Regulation of felling and grazing, check posts on transport routes, and enforcement action against illegal extraction and encroachment.</p></div></details>
          <details><summary>Community participation<svg class="plus" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"/></svg></summary>
            <div class="acc__body"><p>Sapling distribution to farmers, schools and village organisations; joint forest management arrangements around protected blocks.</p></div></details>
        </div>
      </div>
      <div class="card" style="padding:clamp(22px,3vw,32px)">
        <span class="chip">Species focus</span>
        <h3 style="margin-top:.8rem;font-size:1.1rem">What we plant, and why</h3>
        <div class="dl" style="margin-top:14px">
          <div class="dl__row" style="padding:12px"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21v-6M7 15h10l-5-9-5 9Z"/></svg></span><span><b>Juniper (obesht)</b><small>Slow-growing, centuries old, drought hardy</small></span></div>
          <div class="dl__row" style="padding:12px"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21v-6M7 15h10l-5-9-5 9Z"/></svg></span><span><b>Chilghoza pine</b><small>Sulaiman slopes, edible nut, high value</small></span></div>
          <div class="dl__row" style="padding:12px"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21v-6M7 15h10l-5-9-5 9Z"/></svg></span><span><b>Olive-pistacia</b><small>Wild olive and khinjuk associates</small></span></div>
          <div class="dl__row" style="padding:12px"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21v-6M7 15h10l-5-9-5 9Z"/></svg></span><span><b>Mangrove</b><small>Coastal belt, nursery and protection</small></span></div>
        </div>
        <a class="btn btn--sm" style="margin-top:16px" href="resources.html#juniper">Read the ecosystem pages</a>
      </div>
    </div>
  </div>
</section>
""" + cta("Support a plantation", "Community sapling requests and farm forestry partnerships are handled by divisional offices.", "Request saplings", "contact.html"),
)

PAGES["dept-wildlife.html"] = dict(
    title="Wildlife Wing &amp; Protected Areas — Balochistan Forest &amp; Wildlife",
    desc="National parks, wildlife sanctuaries, game reserves, Ramsar wetlands and marine protection.",
    body=dhero("Departments / Wildlife Wing", "Wildlife Wing &amp; protected areas",
               "Notified as an attached department in 2021 — managing parks, sanctuaries, reserves and Pakistan's first marine protected area.",
               ["3 national parks", "14 sanctuaries", "7 game reserves", "5 Ramsar sites"],
               "poster-markhor.jpg") + f"""
<section class="section">
  <div class="wrap-wide">
    {head2("Flagship landscapes", "01", "Protected areas under management", "Swipe through the landscapes the wing is responsible for.", True)}
    <div class="gallery" data-slider data-auto="6500" style="margin-top:28px">
      <div class="gallery__track">
        <div class="gallery__item"><img src="img/poster-hingol.jpg" alt="Hingol canyon"><div class="gallery__body">
          <span class="chip chip--glass">National Park</span><h3>Hingol National Park</h3>
          <p>619,043 hectares in Lasbela, Awaran and Gwadar. Pakistan's largest national park, with marsh crocodile, ibex, urial, chinkara and Houbara bustard.</p></div></div>
        <div class="gallery__item"><img src="img/poster-juniper.jpg" alt="Ziarat juniper"><div class="gallery__body">
          <span class="chip chip--glass">Biosphere</span><h3>Ziarat Juniper Forest</h3>
          <p>110,000 hectares of ancient juniper, declared a UNESCO biosphere reserve in 2013 — a global site for climate and ecology research.</p></div></div>
        <div class="gallery__item"><img src="img/poster-markhor.jpg" alt="Chiltan markhor"><div class="gallery__body">
          <span class="chip chip--glass">National Park</span><h3>Hazarganji-Chiltan</h3>
          <p>27,421 hectares adjoining Quetta, established in 1980 for the endemic Chiltan markhor; more than 800 reported today.</p></div></div>
        <div class="gallery__item"><img src="img/wetland-island.jpg" alt="Astola island"><div class="gallery__body">
          <span class="chip chip--glass">Marine Protected Area</span><h3>Astola Island</h3>
          <p>Pakistan's first marine protected area and a Ramsar site — turtle nesting beaches, seabird colonies and coral communities.</p></div></div>
        <div class="gallery__item"><img src="img/poster-mangrove.jpg" alt="Mangrove creek"><div class="gallery__body">
          <span class="chip chip--glass">Ramsar wetland</span><h3>Miani Hor &amp; coastal wetlands</h3>
          <p>Mangrove-lined lagoons supporting dolphins, migratory waterfowl and coastal livelihoods on the Makran coast.</p></div></div>
      </div>
      <div class="gallery__thumbs">
        <button type="button" aria-current="true" aria-label="Hingol"><img src="img/poster-hingol.jpg" alt=""></button>
        <button type="button" aria-label="Ziarat"><img src="img/poster-juniper.jpg" alt=""></button>
        <button type="button" aria-label="Hazarganji"><img src="img/poster-markhor.jpg" alt=""></button>
        <button type="button" aria-label="Astola"><img src="img/wetland-island.jpg" alt=""></button>
        <button type="button" aria-label="Miani Hor"><img src="img/poster-mangrove.jpg" alt=""></button>
      </div>
    </div>

    <div class="grid g-2" style="margin-top:clamp(30px,4vw,56px);align-items:start">
      <div>
        {head2("Species", "02", "What lives here", "Balochistan sits at the junction of three zoogeographic realms — Palearctic, Oriental and Ethiopian.")}
        <div class="dl" style="margin-top:20px">
          <div class="dl__row"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M8 6c1 1.5 1.5 2.5 1.5 3.5M16 6c-1 1.5-1.5 2.5-1.5 3.5"/><path d="M12 11c2.5 0 4.5 2 4.5 4.3S14.5 20 12 20s-4.5-2.4-4.5-4.7S9.5 11 12 11Z"/></svg></span><span><b>Chiltan markhor</b><small>Endemic — found only in Hazarganji-Chiltan</small></span></div>
          <div class="dl__row"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21c5-2 8-6 8-11V5l-8-2-8 2v5c0 5 3 9 8 11Z"/></svg></span><span><b>Balochistan black bear</b><small>Juniper highlands of Ziarat and Kalat</small></span></div>
          <div class="dl__row"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/></svg></span><span><b>Marine turtles</b><small>Green and olive ridley, Astola and Makran beaches</small></span></div>
          <div class="dl__row"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m3 19 6-10 4 6 3-4 5 8z"/></svg></span><span><b>Urial, ibex &amp; chinkara</b><small>Ungulates of the arid and semi-arid zones</small></span></div>
        </div>
      </div>
      <div class="card" style="padding:clamp(22px,3vw,32px)">
        <span class="chip">Protection</span>
        <h3 style="margin-top:.8rem;font-size:1.1rem">How protection works</h3>
        <ul class="checklist" style="margin-top:14px">
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span><b>Field patrols</b> by watchers and guards, with check posts on access routes.</span></li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span><b>Licensed hunting</b> only in notified game reserves, outside closed seasons.</span></li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span><b>Community reserves</b> give villages a formal stake in wildlife.</span></li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span><b>Reporting</b> of poaching is confidential — use the contact page.</span></li>
        </ul>
        <a class="btn btn--sm" style="margin-top:16px" href="contact.html">Report a wildlife crime</a>
      </div>
    </div>
  </div>
</section>
""" + cta("Visit responsibly", "Permits are required for camping inside sanctuaries; family parks and marked trails are open.", "Plan a visit", "ecotourism.html"),
)

PAGES["dept-soil.html"] = dict(
    title="Soil Conservation — Balochistan Forest &amp; Wildlife",
    desc="Watershed treatment, check dams, gully plugging and rangeland management.",
    body=dhero("Departments / Soil Conservation", "Soil Conservation",
               "In a province where rainfall is scarce and soils are thin, watershed treatment is survival infrastructure.",
               ["Check dams", "Contour trenches", "Rangeland reseeding"],
               "poster-rangeland.jpg") + f"""
<section class="section">
  <div class="wrap-wide split">
    <div data-anim="left">
      {head2("What we build", "01", "Small structures, large effects", "The wing builds the interventions that keep water in the ground instead of running off it.")}
      <div class="dl" style="margin-top:20px">
        <div class="dl__row"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 17h18M6 17V9M12 17V6M18 17v-5"/></svg></span><span><b>Check dams &amp; gully plugs</b><small>Slowing runoff in ephemeral streams</small></span></div>
        <div class="dl__row"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 12h4l2-4 3 8 2-4h7"/></svg></span><span><b>Contour trenches &amp; bunds</b><small>Water harvesting across slopes</small></span></div>
        <div class="dl__row"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 19c3-8 6-11 8-11s5 3 8 11"/></svg></span><span><b>Rangeland reseeding</b><small>Restoring forage and ground cover</small></span></div>
        <div class="dl__row"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/></svg></span><span><b>Spring development</b><small>Protecting and stabilising water sources</small></span></div>
      </div>
    </div>
    <div class="split__media" data-anim="right">
      <div class="media-frame lift3d"><img src="img/rangeland-pastoral.jpg" alt="Rangelands" loading="lazy">
        <div class="media-badge"><b>40,000+</b><span>acres of ground cover to be restored under the juniper project</span></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap-wide">
    {head2("Impact", "02", "Measuring the difference", "Three indicators the wing reports against.", True)}
    <div class="grid g-3 stagger" style="margin-top:26px">
      <div class="card"><b style="font-family:var(--font-display);font-size:1.6rem;color:var(--brand)">2M cft</b><p class="small muted" style="margin-top:.4rem">Soil and water conservation works targeted under the juniper project.</p></div>
      <div class="card"><b style="font-family:var(--font-display);font-size:1.6rem;color:var(--brand)">40,000+</b><p class="small muted" style="margin-top:.4rem">Acres of ground cover to be improved for soil protection and forage.</p></div>
      <div class="card"><b style="font-family:var(--font-display);font-size:1.6rem;color:var(--brand)">1/3</b><p class="small muted" style="margin-top:.4rem">Of departmental range area has potential for improvement.</p></div>
    </div>
  </div>
</section>
""" + cta("Read the watershed explainer", "What a watershed is, and why treating it changes everything downstream.", "Open resources", "resources.html#watershed"),
)

# ============================== RESOURCES ==================================
def eco_block(key, kicker, title, lead, body_text, img, facts, reverse=False):
    f = "".join(f'<div class="card"><b style="font-family:var(--font-display);font-size:1.2rem">{a}</b><p class="small muted">{b}</p></div>' for a, b in facts)
    return f"""<section class="section {'section--alt' if reverse else ''}" id="{key}">
  <div class="wrap-wide split {'split--rev' if reverse else ''}">
    <div data-anim="{'right' if reverse else 'left'}">
      <span class="head2__kicker"><i>◈</i> {kicker}</span>
      <h2 style="margin-top:16px;font-family:var(--font-display);font-weight:600;font-size:clamp(1.7rem,3vw,2.4rem)">{title}</h2>
      <p class="lead" style="margin-top:1rem">{lead}</p>
      <p style="margin-top:.9rem;color:var(--muted)">{body_text}</p>
      <div class="grid g-2" style="margin-top:22px">{f}</div>
    </div>
    <div class="split__media" data-anim="{'left' if reverse else 'right'}">
      <div class="media-frame lift3d"><img src="img/{img}" alt="" loading="lazy"></div>
    </div>
  </div>
</section>"""

PAGES["resources.html"] = dict(
    title="Forest Resources &amp; Ecosystems — Balochistan Forest &amp; Wildlife",
    desc="Juniper forests, rangelands, wetlands, carbon sinks, watersheds and eco-tourism in Balochistan.",
    body=dhero("Resources", "Forest resources &amp; ecosystems",
               "What grows here, what lives here and why it matters — the natural capital of Pakistan's largest province.",
               ["6 forest types", "5 Ramsar sites", "110,000 ha juniper"],
               "poster-juniper.jpg") + eco_block("juniper", "Forest ecosystems", "The junipers of Ziarat: living fossils",
        "Some of these trees are estimated at 2,000 to 5,000 years old. They grow slowly in semi-arid conditions and cannot be replaced within a human lifetime.",
        "Juniperus excelsa dominates, with wild ash and Pistacia khinjuk as associates. Beneath them grow Prunus, Cotoneaster, Crataegus, Ephedra, Berberis and wild rose, over a ground cover of Stipa, Dichanthium and Artemisia. UNESCO declared the forest a biosphere reserve in 2013.",
        "poster-juniper.jpg",
        [("110,000 ha", "World's second-largest juniper forest"), ("2–5,000 yrs", "Estimated age of mature trees"), ("50%+", "Of catalogued species have medicinal value"), ("2013", "Declared a UNESCO biosphere reserve")]) + eco_block("rangeland", "Rangelands", "Pastoral landscapes under pressure",
        "Rangelands cover most of Balochistan's surface. They support livestock, wildlife and watershed function — and they are thinning under overgrazing, drought and fuelwood collection.",
        "The draft Balochistan Rangeland Policy 2026–2035 sets out a decade of restoration: reseeding, rotational grazing, water-point management and community stewardship. It was technically validated at a provincial workshop in Quetta in November 2026.",
        "poster-rangeland.jpg",
        [("Draft policy", "2026–2035 framework"), ("1/3", "Of range area has improvement potential"), ("40,000+", "Acres of ground cover targeted"), ("Nov 2026", "Provincial validation held")], reverse=True) + eco_block("wetlands", "Wetlands &amp; estuaries", "Where the mountains meet the sea",
        "Five Ramsar sites, mangrove creeks and estuaries anchor an extraordinary coastal ecology along the Makran coast.",
        "Astola Island is Pakistan's first marine protected area. Miani Hor, Jiwani, Ormara and Hub Dam complete the Ramsar network, all sitting on an international bird migration route.",
        "wetland-mangrove.jpg",
        [("5", "Ramsar wetlands notified"), ("1st", "Marine protected area: Astola"), ("3", "Species of marine turtle recorded"), ("650 km", "Of Makran coastline")]) + f"""
<section class="section section--alt">
  <div class="wrap-wide">
    {head2("Explainers", "04", "Forests as climate infrastructure", "Short, plain-language answers to the questions we are asked most often.", True)}
    <div class="grid g-2" style="margin-top:28px;align-items:start">
      <article class="card lift3d" id="carbon-sink"><span class="svc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21c5-2 8-6 8-11V5l-8-2-8 2v5c0 5 3 9 8 11Z"/></svg></span>
        <h3 style="margin-top:.9rem;font-size:1.08rem">What is a carbon sink?</h3>
        <p class="small muted" style="margin-top:.5rem">A carbon sink absorbs more carbon than it releases. Forests store carbon in wood, roots and soil; a mature juniper woodland holds centuries of accumulated carbon. Protecting an existing forest is usually cheaper and faster than planting a new one — which is why carbon work begins with protection.</p></article>
      <article class="card lift3d" id="watershed"><span class="svc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 16c3-8 6-11 8-11s5 3 8 11"/><path d="M4 16h16"/></svg></span>
        <h3 style="margin-top:.9rem;font-size:1.08rem">What is a watershed?</h3>
        <p class="small muted" style="margin-top:.5rem">A watershed is the area of land that drains into one stream, spring or reservoir. Treating it — with contour trenches, check dams and vegetation — slows runoff, reduces erosion and lets water soak down to recharge groundwater.</p></article>
      <article class="card lift3d" id="national-park"><span class="svc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m3 19 6-10 4 6 3-4 5 8z"/></svg></span>
        <h3 style="margin-top:.9rem;font-size:1.08rem">What is a national park?</h3>
        <p class="small muted" style="margin-top:.5rem">A legally notified area protected for its ecological, scenic or scientific value, where wildlife and habitat take precedence. Balochistan has three: Hingol, Hazarganji-Chiltan and Ziarat. Visits are welcome; extraction and hunting are not.</p></article>
      <article class="card lift3d" id="sanctuary"><span class="svc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span>
        <h3 style="margin-top:.9rem;font-size:1.08rem">Sanctuary vs. game reserve</h3>
        <p class="small muted" style="margin-top:.5rem">A wildlife sanctuary protects species and habitat with strict limits on entry and use. A game reserve protects wildlife while allowing regulated, licensed hunting of specified species outside closed seasons. Both are notified under the Wildlife Act 2014.</p></article>
    </div>
  </div>
</section>
""" + cta("Learn the landscape", "Ecotourism pages explain where you can go, and what you need before you go.", "Open ecotourism", "ecotourism.html"),
)

# ============================== PORTFOLIO ==================================
def programme(num, title, tag, lead, facts, href):
    f = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in facts)
    return f"""<a class="pcard lift3d shine" href="{href}" data-anim="up"><span class="pcard__halo"></span>
  <div class="pcard__top"><span class="chip">{tag}</span><span class="chip chip--ghost">No. {num}</span></div>
  <h3>{title}</h3><p>{lead}</p>
  <div class="pcard__facts">{f}</div>
  <span class="pcard__cta">Open full programme page <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>"""

PAGES["portfolio.html"] = dict(
    title="Development Portfolio — Balochistan Forest &amp; Wildlife",
    desc="Active PSDP schemes and programmes: TBTTP, BCOP, juniper conservation and the rangeland policy.",
    body=dhero("Programmes", "Active development portfolio",
               "Public-sector development schemes and donor-supported initiatives under implementation right now.",
               ["4 flagship programmes", "Rs 493M juniper project", "COP31 participation"],
               "hero-documents.jpg") + f"""
<section class="section">
  <div class="wrap-wide">
    {head2("Portfolio", "01", "Programmes in motion", "Every card opens a full page with objectives, targets, milestones and downloads.")}
    <div class="pcards" style="margin-top:clamp(24px,3vw,36px)">
      {programme("01", "Upscaling Green Pakistan Programme", "PSDP · TBTTP",
                 "The forestry component of the Ten Billion Tree Tsunami — nurseries, plantations, protection and community mobilisation.",
                 [("18.4M", "saplings / year"), ("All", "divisions covered")], "programme-tbttp.html")}
      {programme("02", "Balochistan Carbon Offset Project", "Climate · BCOP",
                 "Provincial carbon accounting and offset readiness, presented internationally at COP31 in Antalya.",
                 [("COP31", "Antalya 2026"), ("MRV", "carbon accounting")], "programme-bcop.html")}
      {programme("03", "Multi-Sectoral Juniper Conservation", "Conservation · Juniper",
                 "Rs 493.166 million across Ziarat, Quetta, Loralai, Pishin and Sibi over seven years.",
                 [("493.166", "million rupees"), ("7", "years")], "programme-juniper.html")}
      {programme("04", "Balochistan Rangeland Policy", "Policy · 2026–2035",
                 "A decade-long framework for rangeland restoration, rotational grazing and pastoral livelihoods.",
                 [("2026–35", "policy horizon"), ("Nov 2026", "validated")], "programme-rangeland.html")}
    </div>

    <div style="margin-top:clamp(34px,5vw,64px)">
      {head2("How projects run", "02", "From scheme to survival rate", "The lifecycle every development scheme follows.")}
      <div class="grid g-4 stagger" style="margin-top:24px">
        <div class="card"><span class="num" style="font-size:.7rem;font-weight:700;letter-spacing:.16em;color:var(--brand)">STEP 01</span><h3 style="font-size:1rem;margin-top:.5rem">PC-I &amp; approval</h3><p class="small muted" style="margin-top:.3rem">Scheme formulated, costed and approved through the planning process.</p></div>
        <div class="card"><span class="num" style="font-size:.7rem;font-weight:700;letter-spacing:.16em;color:var(--brand)">STEP 02</span><h3 style="font-size:1rem;margin-top:.5rem">Mobilisation</h3><p class="small muted" style="margin-top:.3rem">Site selection, community agreements and nursery preparation.</p></div>
        <div class="card"><span class="num" style="font-size:.7rem;font-weight:700;letter-spacing:.16em;color:var(--brand)">STEP 03</span><h3 style="font-size:1rem;margin-top:.5rem">Execution</h3><p class="small muted" style="margin-top:.3rem">Planting, works construction and protection in the field season.</p></div>
        <div class="card"><span class="num" style="font-size:.7rem;font-weight:700;letter-spacing:.16em;color:var(--brand)">STEP 04</span><h3 style="font-size:1rem;margin-top:.5rem">Monitoring</h3><p class="small muted" style="margin-top:.3rem">Survival counts, physical verification and reporting against targets.</p></div>
      </div>
    </div>
  </div>
</section>
""" + cta("Look at the numbers", "Annual reports and division-wise achievement summaries are published.", "Open downloads", "downloads.html"),
)

# -------- programme sub-pages ----------------------------------------------
def prog_page(slug, kicker, title, lead, img, facts, objectives, milestones, docs, extra=""):
    fac = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in facts)
    obj = "".join(f'<li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span>{o}</span></li>' for o in objectives)
    ms = "".join(f'<div class="tl"><time>{w}</time><b>{t}</b><p>{d}</p></div>' for w, t, d in milestones)
    dc = "".join(f'<a class="dl__row" href="{h}" download><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>{n}</b><small>{s}</small></span><span class="chip">Download</span></a>' for n, s, h in docs)
    PAGES[slug] = dict(
        title=f"{title} — Balochistan Forest &amp; Wildlife",
        desc=lead[:150],
        body=dhero(kicker, title, lead, [f[0] for f in facts], img) + f"""
<section class="section">
  <div class="wrap-wide">
    <div class="facts" data-anim="up">{fac}</div>
    <div class="grid g-2" style="margin-top:clamp(30px,4vw,54px);align-items:start">
      <div>
        {head2("Objectives", "01", "What this programme sets out to do", "Targets are reported against annually.", )}
        <ul class="checklist" style="margin-top:20px">{obj}</ul>
        {extra}
      </div>
      <div>
        <div class="card" style="padding:clamp(22px,3vw,30px)">
          <span class="chip">Milestones</span>
          <div class="timeline" style="margin-top:18px">{ms}</div>
        </div>
      </div>
    </div>
    <div style="margin-top:clamp(30px,4vw,54px)">
      {head2("Documents", "02", "Download the paperwork", "Official documents open as PDFs.")}
      <div class="dl" style="margin-top:20px">{dc}</div>
      <div style="display:flex;gap:.7rem;flex-wrap:wrap;margin-top:24px">
        <a class="btn btn--ghost" href="portfolio.html">← All programmes</a>
        <a class="btn" href="contact.html">Ask about this programme</a>
      </div>
    </div>
  </div>
</section>
""" + cta("Something to add?", "Field observations, research proposals and partnership enquiries are welcome.", "Contact the programme team", "contact.html"),
    )


prog_page("programme-tbttp.html", "Programmes / TBTTP",
          "Upscaling Green Pakistan Programme",
          "The forestry component of the Ten Billion Tree Tsunami — nursery development, plantation, protection and community mobilisation across every division.",
          "forestry-nursery.jpg",
          [("18.4M", "Saplings / year"), ("All", "Divisions"), ("PSDP", "Federal + provincial")],
          ["Raise indigenous seedlings in departmental nurseries at scale.",
           "Establish block, avenue and farm plantations on departmental and private land.",
           "Protect existing natural forest through check posts and patrols.",
           "Distribute saplings to farmers, schools and community organisations.",
           "Record survival rates site by site and report annually."],
          [("2024", "Scheme extended", "Second phase of plantation and nursery works approved."),
           ("2025", "Nursery expansion", "New nursery capacity added in the southern divisions."),
           ("2026", "18.4M saplings", "Planting target for the current season across all divisions."),
           ("2027", "Survival audit", "Independent verification of plantation survival rates.")],
          [("Upscaling GPP — scheme brief", "PDF · Objectives and targets", "downloads/tbttp-brief.pdf"),
           ("Plantation achievement summary", "PDF · Division-wise figures", "downloads/plantation-summary.pdf")])

prog_page("programme-bcop.html", "Programmes / BCOP",
          "Balochistan Carbon Offset Project",
          "Building provincial carbon accounting capability and presenting Balochistan's climate resilience work on the international stage at COP31.",
          "poster-hingol.jpg",
          [("COP31", "Antalya, Türkiye"), ("MRV", "Measurement, reporting, verification")],
          ["Establish a provincial carbon baseline for forest and rangeland cover.",
           "Build measurement, reporting and verification (MRV) capacity inside the department.",
           "Identify credible offset opportunities linked to juniper and rangeland restoration.",
           "Represent the province in national and international climate processes, including COP31.",
           "Channel climate finance toward protection rather than replacement planting."],
          [("Nov 2025", "Scoping", "Baseline work and partner engagement begin."),
           ("Sep 2026", "COP31 preparation", "Provincial resilience case study prepared for Antalya."),
           ("Nov 2026", "COP31 participation", "Department presents climate resilience efforts at COP31, Türkiye."),
           ("2027", "MRV handover", "Carbon accounting functions transferred to departmental staff.")],
          [("BCOP concept note", "PDF · Objectives and approach", "downloads/bcop-concept.pdf"),
           ("COP31 delegation brief", "PDF · Provincial case study", "downloads/bcop-cop31.pdf")])

prog_page("programme-juniper.html", "Programmes / Juniper",
          "Multi-Sectoral Juniper Conservation",
          "Rs 493.166 million over seven years to protect the world's second-largest juniper forest and the watersheds around it.",
          "poster-juniper.jpg",
          [("Rs 493.166M", "Total cost"), ("7 years", "Duration"), ("5 districts", "Ziarat, Quetta, Loralai, Pishin, Sibi")],
          ["Increase ground cover for soil protection and livestock forage across 40,000+ acres.",
           "Improve watershed values through 2 million cft of soil and water conservation works.",
           "Regenerate juniper through protection, enclosure and assisted natural regeneration.",
           "Reduce fuelwood pressure through efficient stoves and alternative energy pilots.",
           "Involve communities in joint management of juniper blocks."],
          [("2023", "Approval", "Project approved at Rs 493.166 million for seven years."),
           ("2024", "Enclosure works", "Priority juniper blocks fenced and protected from grazing."),
           ("2025", "Watershed works", "Check dams and contour trenches delivered in Ziarat and Kalat."),
           ("2026", "Mid-term review", "Ground cover and survival measured against targets.")],
          [("Juniper project PC-I summary", "PDF · Cost and components", "downloads/juniper-pci.pdf"),
           ("Ziarat biosphere nomination dossier", "PDF · UNESCO submission (2016)", "downloads/ziarat-unesco.pdf")])

prog_page("programme-rangeland.html", "Programmes / Policy",
          "Balochistan Rangeland Policy 2026–2035",
          "A decade-long framework for rangeland restoration, rotational grazing, water-point management and pastoral livelihoods — validated in November 2026.",
          "poster-rangeland.jpg",
          [("2026–2035", "Policy horizon"), ("17 Nov 2026", "Provincial validation"), ("5 Oct 2026", "Stakeholder consultation")],
          ["Halt the decline in rangeland productivity and ground cover.",
           "Introduce rotational grazing and resting periods agreed with communities.",
           "Manage water points so that grazing pressure is distributed evenly.",
           "Recognise and formalise customary pastoral institutions.",
           "Link rangeland restoration to carbon and biodiversity finance."],
          [("5 Oct 2026", "Stakeholders' consultation", "Multi-stakeholder consultation held in Quetta to review priorities."),
           ("14 Oct 2026", "Draft published", "Draft Balochistan Rangeland Policy 2026 released for review."),
           ("17 Nov 2026", "Technical validation", "One-day provincial workshop at Pishin Stop, Quetta."),
           ("2027", "Notification", "Formal notification and implementation guidelines.")],
          [("Draft Rangeland Policy 2026–2035", "PDF · Consultation draft", "downloads/rangeland-policy-2026.pdf"),
           ("Validation workshop report", "PDF · 17 November 2026", "downloads/rangeland-validation.pdf")])

# ============================== ECOTOURISM =================================
PAGES["ecotourism.html"] = dict(
    title="Ecotourism — Balochistan Forest &amp; Wildlife",
    desc="Family parks, nature trails, camping permits and responsible visiting in Balochistan's protected areas.",
    body=dhero("Resources / Ecotourism", "Visit, but tread lightly",
               "Responsible tourism is one of the strongest incentives for conservation — when a forest earns income for the people around it, it gains protectors.",
               ["3 national parks", "Family parks", "Permit guidance"],
               "poster-mangrove.jpg") + f"""
<section class="section">
  <div class="wrap-wide">
    <div class="grid g-3 stagger">
      <div class="card lift3d"><span class="svc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m3 19 6-10 4 6 3-4 5 8z"/><circle cx="7" cy="6" r="2"/></svg></span><h3 style="margin-top:.9rem;font-size:1.05rem">Family parks</h3><p class="small muted" style="margin-top:.4rem">Maintained green spaces and picnic sites near Quetta and the divisional headquarters.</p></div>
      <div class="card lift3d"><span class="svc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 18c3-6 6-9 9-9s6 3 9 9"/><path d="M12 9V3"/></svg></span><h3 style="margin-top:.9rem;font-size:1.05rem">Nature trails</h3><p class="small muted" style="margin-top:.4rem">Marked routes through the juniper forest and inside the national parks.</p></div>
      <div class="card lift3d"><span class="svc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 20 20 4M6 4l14 16"/></svg></span><h3 style="margin-top:.9rem;font-size:1.05rem">Camping</h3><p class="small muted" style="margin-top:.4rem">Only with prior written approval from the Wildlife Wing inside sanctuaries.</p></div>
    </div>

    <div class="grid g-2" style="margin-top:clamp(30px,4vw,54px);align-items:start">
      <div>
        {head2("Where to go", "01", "Three landscapes worth the drive", "Each has a different season, a different access route and a different set of rules.")}
        <div class="dl" style="margin-top:20px">
          <a class="dl__row" href="dept-wildlife.html"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21s7-5.6 7-11a7 7 0 1 0-14 0c0 5.4 7 11 7 11Z"/></svg></span><span><b>Hazarganji-Chiltan National Park</b><small>20 km from Quetta · markhor · year-round access</small></span><span class="chip">Nearby</span></a>
          <a class="dl__row" href="resources.html#juniper"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21v-6M7 15h10l-5-9-5 9Z"/></svg></span><span><b>Ziarat Juniper Forest</b><small>2,400 m altitude · spring to autumn recommended</small></span><span class="chip">Biosphere</span></a>
          <a class="dl__row" href="dept-wildlife.html"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m3 19 6-10 4 6 3-4 5 8z"/></svg></span><span><b>Hingol National Park</b><small>Makran Coastal Highway · cooler months only</small></span><span class="chip">Largest</span></a>
          <a class="dl__row" href="resources.html#wetlands"><span class="dl__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 8c3 0 3 2 6 2s3-2 6-2 3 2 6 2"/></svg></span><span><b>Astola Island</b><small>Boat access from Gwadar · turtle nesting season</small></span><span class="chip">Marine</span></a>
        </div>
      </div>
      <div class="card" style="padding:clamp(22px,3vw,32px)">
        <span class="chip chip--accent">Before you go</span>
        <h3 style="margin-top:.8rem;font-size:1.1rem">Rules that keep these places alive</h3>
        <ul class="checklist" style="margin-top:14px">
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span>Carry your waste out. Nothing is buried on site.</span></li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span>No fires near juniper — the bark is paper-thin.</span></li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span>Drone use requires written permission.</span></li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span>Hire local guides — it is the cheapest conservation subsidy there is.</span></li>
        </ul>
        <a class="btn btn--sm" style="margin-top:16px" href="contact.html">Request a visit permit</a>
      </div>
    </div>
  </div>
</section>
""" + cta("Bring your students", "Guided field visits for schools and universities can be arranged with divisional offices.", "Arrange a visit", "contact.html"),
)

# ============================== CLIMATE ====================================
PAGES["climate.html"] = dict(
    title="Climate &amp; Carbon — Balochistan Forest &amp; Wildlife",
    desc="How the department treats forests as climate infrastructure: carbon sinks, watersheds and the BCOP programme.",
    body=dhero("Resources / Climate", "Climate &amp; carbon",
               "Forests are not a luxury in Balochistan. They are the water, the soil and the climate security of the province.",
               ["Carbon sinks", "BCOP", "COP31", "Watersheds"],
               "poster-hingol.jpg") + f"""
<section class="section">
  <div class="wrap-wide">
    <div class="grid g-3 stagger">
      <div class="card lift3d"><span class="chip">Sink</span><h3 style="margin-top:.8rem;font-size:1.05rem">Protection is mitigation</h3><p class="small muted" style="margin-top:.4rem">A mature juniper holds centuries of accumulated carbon. Keeping it standing is faster and cheaper than any replacement planting scheme.</p></div>
      <div class="card lift3d"><span class="chip">Adaptation</span><h3 style="margin-top:.8rem;font-size:1.05rem">Cover holds water</h3><p class="small muted" style="margin-top:.4rem">Ground cover slows runoff, feeds springs and buffers villages against drought and flash flood.</p></div>
      <div class="card lift3d"><span class="chip chip--accent">Finance</span><h3 style="margin-top:.8rem;font-size:1.05rem">Carbon can pay</h3><p class="small muted" style="margin-top:.4rem">Credible MRV turns protection into a revenue stream for the communities who do the protecting.</p></div>
    </div>

    <div class="grid g-2" style="margin-top:clamp(30px,4vw,56px);align-items:start">
      <div>
        {head2("Programme", "01", "Balochistan Carbon Offset Project", "Provincial carbon accounting, offset readiness, and a seat at the international table.")}
        <div class="meter" style="margin-top:22px"><div class="meter__top"><b>Provincial forest carbon baseline</b><span>72%</span></div><div class="meter__bar"><i style="--val:72%"></i></div></div>
        <div class="meter" style="margin-top:16px"><div class="meter__top"><b>MRV capacity built in-house</b><span>58%</span></div><div class="meter__bar"><i style="--val:58%"></i></div></div>
        <div class="meter" style="margin-top:16px"><div class="meter__top"><b>Offset pipeline identified</b><span>41%</span></div><div class="meter__bar"><i style="--val:41%"></i></div></div>
        <p class="tiny muted" style="margin-top:14px">Indicative progress for this redesign; replace with verified figures before publication.</p>
        <a class="btn" style="margin-top:20px" href="programme-bcop.html">Open the full programme page</a>
      </div>
      <div class="split__media">
        <div class="media-frame lift3d"><img src="img/poster-juniper.jpg" alt="" loading="lazy">
          <div class="media-badge"><b>110,000 ha</b><span>of standing juniper — the province's largest carbon store</span></div>
        </div>
      </div>
    </div>
  </div>
</section>
""" + cta("Read the explainers", "Carbon sinks and watersheds, explained in plain language.", "Open resources", "resources.html"),
)

# ============================== DOWNLOADS ==================================
def doc(name, meta, href):
    return f"""<a class="doc" href="{href}" download data-cat="docs">
  <span class="doc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span>
  <span><b>{name}</b><small>{meta}</small></span>
  <span class="chip">PDF</span></a>"""

PAGES["downloads.html"] = dict(
    title="Downloads — Acts, Policies, Forms &amp; Reports",
    desc="Download acts, rules, policies, forms and annual reports of the Balochistan Forest & Wildlife Department.",
    body=dhero("Downloads", "Downloads &amp; publications",
               "The legal framework, policy documents, service forms and reports — real files, ready to download.",
               ["12 documents", "Acts &amp; rules", "Policies", "Forms", "Reports"],
               "hero-documents.jpg") + f"""
<section class="section">
  <div class="wrap-wide">
    <div class="fchips" data-filter-group="self" style="margin-bottom:26px">
      <button type="button" data-filter="all" aria-pressed="true">All documents</button>
      <button type="button" data-filter="legal" aria-pressed="false">Acts &amp; rules</button>
      <button type="button" data-filter="policy" aria-pressed="false">Policies</button>
      <button type="button" data-filter="form" aria-pressed="false">Forms</button>
      <button type="button" data-filter="report" aria-pressed="false">Reports</button>
    </div>

    <div class="grid g-2" style="align-items:start;gap:26px">
      <div>
        {head2("Legal", "01", "Acts, rules &amp; codes", "Primary legislation and the rules that make it enforceable.")}
        <div class="dl" style="margin-top:18px">
          <a class="doc" href="downloads/wildlife-act-2014.pdf" download data-cat="legal"><span class="doc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Balochistan Wildlife Act 2014</b><small>PDF · Protection, preservation, management &amp; conservation</small></span><span class="chip">PDF</span></a>
          <a class="doc" href="downloads/wildlife-rules-2015.pdf" download data-cat="legal"><span class="doc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Wildlife Protection Rules 2015</b><small>PDF · Operational rules</small></span><span class="chip">PDF</span></a>
          <a class="doc" href="downloads/rules-of-business.pdf" download data-cat="legal"><span class="doc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Rules of Business — Forest &amp; Wildlife</b><small>PDF · Administrative framework</small></span><span class="chip">PDF</span></a>
        </div>

        <div style="margin-top:34px">
          {head2("Forms", "03", "Public services desk", "Applications for permits, visits and saplings.")}
          <div class="dl" style="margin-top:18px">
            <a class="doc" href="downloads/tree-felling-application.pdf" download data-cat="form"><span class="doc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Tree felling / timber transport application</b><small>PDF · Submit to the Divisional Forest Officer</small></span><span class="chip">Form</span></a>
            <a class="doc" href="downloads/visit-permit-request.pdf" download data-cat="form"><span class="doc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Visit &amp; camping permission request</b><small>PDF · Protected areas</small></span><span class="chip">Form</span></a>
            <a class="doc" href="downloads/sapling-requisition.pdf" download data-cat="form"><span class="doc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Sapling requisition form</b><small>PDF · Nursery distribution</small></span><span class="chip">Form</span></a>
          </div>
        </div>
      </div>

      <div>
        <div>
          {head2("Policies", "02", "Plans, policies &amp; strategies", "Provincial frameworks currently in force or in consultation.")}
          <div class="dl" style="margin-top:18px">
            <a class="doc" href="downloads/rangeland-policy-2026.pdf" download data-cat="policy"><span class="doc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Draft Balochistan Rangeland Policy 2026–2035</b><small>PDF · Consultation draft, validated Nov 2026</small></span><span class="chip chip--accent">New</span></a>
            <a class="doc" href="downloads/wildlife-policy-2020.pdf" download data-cat="policy"><span class="doc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Balochistan Wildlife Conservation Policy 2020</b><small>PDF · Adopted policy</small></span><span class="chip">PDF</span></a>
            <a class="doc" href="downloads/juniper-pci.pdf" download data-cat="policy report"><span class="doc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Juniper Conservation PC-I summary</b><small>PDF · Rs 493.166 million, 7 years</small></span><span class="chip">PDF</span></a>
          </div>
        </div>

        <div style="margin-top:34px">
          {head2("Reports", "04", "Annual reports", "Progress, statistics and division-wise achievement.")}
          <div class="dl" style="margin-top:18px">
            <a class="doc" href="downloads/annual-report-2025-26.pdf" download data-cat="report"><span class="doc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Departmental annual report 2025–26</b><small>PDF · Progress and statistics</small></span><span class="chip">PDF</span></a>
            <a class="doc" href="downloads/plantation-summary.pdf" download data-cat="report"><span class="doc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Plantation achievement summary</b><small>PDF · Division-wise figures</small></span><span class="chip">PDF</span></a>
            <a class="doc" href="downloads/rangeland-validation.pdf" download data-cat="report"><span class="doc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 20h16"/></svg></span><span><b>Rangeland validation workshop report</b><small>PDF · 17 November 2026, Quetta</small></span><span class="chip">PDF</span></a>
          </div>
        </div>
      </div>
    </div>

    <div class="card" style="margin-top:clamp(30px,4vw,50px);display:flex;align-items:center;gap:18px;flex-wrap:wrap;justify-content:space-between">
      <div><b style="font-size:1rem">Need something that is not listed?</b><p class="small muted" style="margin-top:.2rem">Request a document from the record office and we will publish it here.</p></div>
      <a class="btn" href="contact.html">Request a document</a>
    </div>
  </div>
</section>
""" + cta("Looking for a job?", "Vacancies are advertised with full criteria and deadlines.", "Open careers", "jobs.html"),
)

# ============================== NEWS =======================================
def news_card(img, cat, title, date, where, excerpt, href, tag):
    return f"""<article class="post shine" data-cat="{tag}" data-anim="up">
  <div class="post__media"><img src="img/{img}" alt="" loading="lazy"><span class="post__cat">{cat}</span></div>
  <div class="post__body">
    <div class="post__meta"><span>{date}</span><i></i><span>{where}</span></div>
    <h3><a href="{href}">{title}</a></h3>
    <p class="post__excerpt">{excerpt}</p>
    <a class="link-arrow" href="{href}">Read more <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
  </div>
</article>"""

PAGES["news.html"] = dict(
    title="News &amp; Events — Balochistan Forest &amp; Wildlife",
    desc="Latest news, workshops, consultations and field visits from the department.",
    body=dhero("Media / News &amp; events", "News &amp; events",
               "Workshops, consultations, divisional visits and programme updates from across the department.",
               ["Updated November 2026", "Filter by topic"],
               "hero-news.jpg") + f"""
<section class="section">
  <div class="wrap-wide">
    <div class="fchips" data-filter-group="self" style="margin-bottom:26px">
      <button type="button" data-filter="all" aria-pressed="true">All</button>
      <button type="button" data-filter="policy" aria-pressed="false">Policy</button>
      <button type="button" data-filter="project" aria-pressed="false">Projects</button>
      <button type="button" data-filter="visit" aria-pressed="false">Visits</button>
    </div>
    <div class="grid g-2" style="gap:clamp(18px,2.4vw,28px)">
      {news_card("thumb-rangeland.jpg", "Policy", "Validation of Draft Balochistan Rangeland Policy 2026–2035", "23 November 2026", "Quetta", "A one-day provincial workshop for technical validation was held on 17 November 2026 at Pishin Stop, Quetta, with districts and development partners.", "programme-rangeland.html", "policy")}
      {news_card("thumb-bcop.jpg", "Project", "Balochistan Carbon Offset Project at COP31", "8 November 2026", "Antalya · Türkiye", "The department highlighted climate resilience efforts as global leaders gathered for the 31st UN Climate Change Conference.", "programme-bcop.html", "project")}
      {news_card("thumb-ecotourism.jpg", "Visit", "A step toward green spaces and eco-tourism in Quetta", "14 October 2026", "Quetta", "The Secretary reviewed development works at the Wildlife Office and Family Park during an official visit.", "ecotourism.html", "visit")}
      {news_card("thumb-undp.jpg", "Policy", "Stakeholders' consultation held on 5 October 2026", "14 October 2026", "Quetta", "A multi-stakeholder consultation reviewed rangeland priorities, grazing management and community participation.", "programme-rangeland.html", "policy")}
      {news_card("thumb-policy.jpg", "Policy", "Draft Balochistan Rangeland Policy 2026 published", "14 October 2026", "Quetta", "The draft policy was released for stakeholder review ahead of provincial validation.", "downloads.html", "policy")}
      {news_card("thumb-kalat.jpg", "Visit", "Secretary Forests visits Kalat &amp; Makran divisions", "16 September 2026", "Kalat · Makran", "Field review of plantation sites, nurseries and protection works in the southern divisions.", "dept-forestry.html", "visit")}
      {news_card("thumb-zhob.jpg", "Visit", "Secretary Forests visits Loralai &amp; Zhob divisions", "16 September 2026", "Loralai · Zhob", "Review of chilghoza plantations and watershed treatment works in the north-east.", "dept-soil.html", "visit")}
      {news_card("thumb-cm.jpg", "Project", "Meeting with the Chief Minister of Balochistan", "19 September 2026", "Quetta", "Departmental secretaries briefed the Chief Minister on the provincial conservation agenda and development portfolio.", "portfolio.html", "project")}
    </div>
  </div>
</section>
""" + cta("Subscribe for updates", "Field notices, tenders and new publications — a few times a month.", "Get in touch", "contact.html"),
)

# ============================== JOBS =======================================
def job_row(title, wing, district, posts, closes):
    return f"""<tr data-cat="{wing.lower()}"><td><b>{title}</b></td><td>{wing}</td><td>{district}</td><td>{posts}</td><td>{closes}</td>
    <td><a class="btn btn--sm" href="contact.html">Apply</a></td></tr>"""

PAGES["jobs.html"] = dict(
    title="Jobs &amp; Careers — Balochistan Forest &amp; Wildlife",
    desc="Current vacancies in the Forest & Wildlife Department with criteria, districts and closing dates.",
    body=dhero("Media / Careers", "Jobs &amp; careers",
               "Field posts, technical posts and management roles — advertised with criteria, districts and closing dates.",
               ["8 open positions", "Forest guards", "Wildlife watchers", "Technical"],
               "poster-markhor.jpg") + f"""
<section class="section">
  <div class="wrap-wide">
    <div class="facts" data-anim="up">
      <div><b data-count="8">8</b><span>Open positions</span></div>
      <div><b data-count="6">6</b><span>Districts hiring</span></div>
      <div><b>30 Dec</b><span>Next closing date</span></div>
      <div><b data-count="3">3</b><span>Wings recruiting</span></div>
    </div>

    <div class="grid g-2" style="margin-top:clamp(30px,4vw,54px);align-items:start">
      <div>
        {head2("Vacancies", "01", "Current openings", "Filter by wing. Applications go through the provincial public service commission unless stated otherwise.")}
        <div class="fchips" data-filter-group="self" style="margin-top:18px">
          <button type="button" data-filter="all" aria-pressed="true">All</button>
          <button type="button" data-filter="forestry" aria-pressed="false">Forestry</button>
          <button type="button" data-filter="wildlife" aria-pressed="false">Wildlife</button>
          <button type="button" data-filter="soil" aria-pressed="false">Soil</button>
        </div>
      </div>
      <div class="card" style="padding:20px">
        <span class="chip">How to apply</span>
        <p class="small muted" style="margin-top:.6rem">Complete the application form, attach attested documents and submit to the divisional office for the district you are applying in. Late or incomplete applications are not entertained.</p>
        <a class="btn btn--sm" style="margin-top:12px" href="downloads/tree-felling-application.pdf">Download application form</a>
      </div>
    </div>

    <div class="tablewrap" style="margin-top:22px">
      <table class="tbl">
        <thead><tr><th>Position</th><th>Wing</th><th>District</th><th>Posts</th><th>Closes</th><th></th></tr></thead>
        <tbody>
          {job_row("Forest Guard", "Forestry", "Ziarat", "12", "30 Dec 2026")}
          {job_row("Forest Guard", "Forestry", "Kalat", "8", "30 Dec 2026")}
          {job_row("Wildlife Watcher", "Wildlife", "Quetta", "6", "30 Dec 2026")}
          {job_row("Wildlife Watcher", "Wildlife", "Gwadar", "4", "15 Jan 2027")}
          {job_row("Soil Conservation Assistant", "Soil", "Loralai", "5", "15 Jan 2027")}
          {job_row("Nursery Supervisor", "Forestry", "Zhob", "3", "15 Jan 2027")}
          {job_row("Range Officer (technical)", "Forestry", "Quetta", "2", "31 Jan 2027")}
          {job_row("GIS / Monitoring Officer", "Wildlife", "Quetta", "1", "31 Jan 2027")}
        </tbody>
      </table>
    </div>
    <p class="tiny muted" style="margin-top:12px">Vacancy data is illustrative for this redesign — connect it to the official recruitment record before launch.</p>

    <div style="margin-top:clamp(30px,4vw,54px)">
      {head2("Process", "02", "From application to posting", "Four steps, in order.")}
      <div class="grid g-4 stagger" style="margin-top:24px">
        <div class="card"><span class="num" style="font-size:.7rem;font-weight:700;letter-spacing:.16em;color:var(--brand)">STEP 01</span><h3 style="font-size:1rem;margin-top:.5rem">Application</h3><p class="small muted" style="margin-top:.3rem">Submit the form with documents to the relevant divisional office.</p></div>
        <div class="card"><span class="num" style="font-size:.7rem;font-weight:700;letter-spacing:.16em;color:var(--brand)">STEP 02</span><h3 style="font-size:1rem;margin-top:.5rem">Shortlisting</h3><p class="small muted" style="margin-top:.3rem">Eligibility and document verification against the advertised criteria.</p></div>
        <div class="card"><span class="num" style="font-size:.7rem;font-weight:700;letter-spacing:.16em;color:var(--brand)">STEP 03</span><h3 style="font-size:1rem;margin-top:.5rem">Test &amp; interview</h3><p class="small muted" style="margin-top:.3rem">Written or practical assessment followed by a departmental panel.</p></div>
        <div class="card"><span class="num" style="font-size:.7rem;font-weight:700;letter-spacing:.16em;color:var(--brand)">STEP 04</span><h3 style="font-size:1rem;margin-top:.5rem">Posting</h3><p class="small muted" style="margin-top:.3rem">Offer, medical clearance and posting to a divisional formation.</p></div>
      </div>
    </div>
  </div>
</section>
""" + cta("Questions about a post?", "Reach the divisional office for the district you are applying in.", "Contact the department", "contact.html"),
)

# ============================== CONTACT ====================================
PAGES["contact.html"] = dict(
    title="Contact Us — Balochistan Forest &amp; Wildlife",
    desc="Contact the department: secretariat, wings, divisional offices and the reporting helpline.",
    body=dhero("Contact", "Contact the department",
               "Reach the secretariat, a specific wing, or the district office nearest to you.",
               ["Secretariat, Quetta", "Mon–Fri · 09:00–17:00", "Confidential reporting"],
               "poster-juniper.jpg") + f"""
<section class="section">
  <div class="wrap-wide contact-grid" style="display:grid;grid-template-columns:.85fr 1.15fr;gap:clamp(22px,3.5vw,48px);align-items:start">
    <div>
      {head2("Get in touch", "01", "Secretariat &amp; helpline", "The head office handles policy, permits at provincial level and media enquiries.")}
      <div class="grid" style="margin-top:22px;gap:12px">
        <div class="contact-item"><span class="svc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21s7-5.6 7-11a7 7 0 1 0-14 0c0 5.4 7 11 7 11Z"/><circle cx="12" cy="10" r="2.6"/></svg></span><div><b>Head office</b><span>Forest Secretariat, Sandeman Road, Quetta, Balochistan</span></div></div>
        <div class="contact-item"><span class="svc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6.5 3.5h3l1.6 4-2 1.5a12 12 0 0 0 5.9 5.9l1.5-2 4 1.6v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2Z"/></svg></span><div><b>Telephone</b><span><a href="tel:+92812920245">+92 81 920 245</a></span></div></div>
        <div class="contact-item"><span class="svc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/></svg></span><div><b>Email</b><span><a href="mailto:info@forest.balochistan.gov.pk">info@forest.balochistan.gov.pk</a></span></div></div>
        <div class="contact-item"><span class="svc__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><div><b>Office hours</b><span>Monday to Friday, 09:00 – 17:00 (PKT)</span></div></div>
      </div>

      <div class="map-frame" style="margin-top:16px">
        <svg viewBox="0 0 400 250" role="img" aria-label="Illustrative map showing the Forest Secretariat in Quetta">
          <rect width="400" height="250" fill="var(--surface-2)"/>
          <g stroke="var(--line-strong)" stroke-width="1" fill="none"><path d="M0 60h400M0 120h400M0 180h400M60 0v250M140 0v250M220 0v250M300 0v250"/></g>
          <path d="M0 205 L120 168 L240 198 L400 158" stroke="var(--line-strong)" stroke-width="7" fill="none"/>
          <path d="M0 205 L120 168 L240 198 L400 158" stroke="var(--brand)" stroke-width="2.5" fill="none" opacity=".55"/>
          <circle cx="205" cy="120" r="34" fill="var(--brand)" opacity=".10"/>
          <circle cx="205" cy="120" r="16" fill="var(--brand)" opacity=".18"/>
          <circle cx="205" cy="120" r="7" fill="var(--brand)"/>
          <rect x="139" y="150" width="132" height="42" rx="9" fill="var(--surface)" stroke="var(--line)" stroke-width="1"/>
          <text x="205" y="167" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="700" fill="var(--text)">Forest Secretariat</text>
          <text x="205" y="183" text-anchor="middle" font-family="sans-serif" font-size="9" fill="var(--muted)">Sandeman Road · Quetta</text>
        </svg>
      </div>
      <div style="display:flex;gap:.6rem;flex-wrap:wrap;margin-top:14px">
        <button class="btn btn--ghost btn--sm" type="button" data-copy="info@forest.balochistan.gov.pk">Copy email</button>
        <button class="btn btn--ghost btn--sm" type="button" data-copy="+92 81 920 245">Copy phone</button>
      </div>
    </div>

    <div>
      <div class="card" style="padding:clamp(22px,3vw,36px)">
        <span class="head2__kicker"><i>✉</i> Write to us</span>
        <h2 style="margin-top:14px;font-size:clamp(1.4rem,2.4vw,1.9rem);font-family:var(--font-display);font-weight:600">Send a message</h2>
        <p class="small muted" style="margin-top:.5rem">For permits, research requests, partnerships or complaints. We reply within three working days.</p>
        <form class="formgrid" data-form style="margin-top:20px" novalidate>
          <div class="row2">
            <div class="fld"><label for="c-name">Full name</label><input id="c-name" name="name" type="text" placeholder="Your name" required autocomplete="name"><span class="err">Please enter your name.</span></div>
            <div class="fld"><label for="c-email">Email</label><input id="c-email" name="email" type="email" placeholder="you@example.com" required autocomplete="email"><span class="err">Please enter a valid email address.</span></div>
          </div>
          <div class="row2">
            <div class="fld"><label for="c-org">Organisation <span class="hint">(optional)</span></label><input id="c-org" name="org" type="text" placeholder="Department, university, NGO"></div>
            <div class="fld"><label for="c-topic">Topic</label>
              <select id="c-topic" name="topic">
                <option>General enquiry</option><option>Permits &amp; NOCs</option><option>Research access</option>
                <option>Report wildlife crime</option><option>Media &amp; press</option><option>Careers</option>
              </select>
            </div>
          </div>
          <div class="fld"><label for="c-msg">Message</label><textarea id="c-msg" name="message" placeholder="How can we help?" required></textarea><span class="err">Please write a short message.</span></div>
          <div class="fld"><label style="display:flex;gap:.6rem;align-items:flex-start;font-weight:400;font-size:.8rem;color:var(--muted)"><input type="checkbox" required style="width:auto;margin-top:.2rem"> <span>I understand this form is a front-end demonstration and that no data leaves the browser.</span></label></div>
          <div style="display:flex;gap:.7rem;flex-wrap:wrap">
            <button class="btn" type="submit">Send message <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 12h14M13 6l6 6-6 6"/></svg></button>
            <a class="btn btn--ghost" href="downloads.html">Downloads &amp; forms</a>
          </div>
        </form>
        <div class="receipt" data-receipt style="margin-top:18px">
          <b>Message prepared ✓</b>
          <p>Your reference is <code data-ref>BFWD-00000</code>. In the live deployment this would be emailed to the relevant wing and you would receive a copy.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--alt" id="accessibility">
  <div class="wrap-wide">
    {head2("Directory", "02", "Divisional offices", "Field offices handle local permits, plantation matters and wildlife incidents.", True)}
    <div class="grid g-3 stagger" style="margin-top:26px">
      <div class="card"><span class="chip">Division</span><h3 style="font-size:1.02rem;margin-top:.7rem">Quetta</h3><p class="small muted" style="margin-top:.3rem">Divisional Forest Officer, Quetta<br>+92 81 920 245</p></div>
      <div class="card"><span class="chip">Division</span><h3 style="font-size:1.02rem;margin-top:.7rem">Ziarat</h3><p class="small muted" style="margin-top:.3rem">Juniper biosphere &amp; plantations<br>+92 83 310 112</p></div>
      <div class="card"><span class="chip">Division</span><h3 style="font-size:1.02rem;margin-top:.7rem">Kalat</h3><p class="small muted" style="margin-top:.3rem">Harboi ranges &amp; rangelands<br>+92 84 440 118</p></div>
      <div class="card"><span class="chip">Division</span><h3 style="font-size:1.02rem;margin-top:.7rem">Makran</h3><p class="small muted" style="margin-top:.3rem">Hingol NP &amp; coastal areas<br>+92 85 224 031</p></div>
      <div class="card"><span class="chip">Division</span><h3 style="font-size:1.02rem;margin-top:.7rem">Zhob</h3><p class="small muted" style="margin-top:.3rem">Chilghoza &amp; watershed works<br>+92 82 261 407</p></div>
      <div class="card"><span class="chip">Division</span><h3 style="font-size:1.02rem;margin-top:.7rem">Loralai</h3><p class="small muted" style="margin-top:.3rem">Rangeland &amp; farm forestry<br>+92 82 460 216</p></div>
    </div>
    <p class="tiny muted center" style="margin-top:20px">Telephone numbers are illustrative placeholders for this redesign.</p>
  </div>
</section>
""" ,
)


# ------------------------------------------------------------------ write out
count = 0
for name, meta in PAGES.items():
    (V2 / name).write_text(SHELL.format(title=meta["title"], desc=meta["desc"], body=meta["body"]), encoding="utf-8")
    count += 1
print(f"generated {count} pages")
