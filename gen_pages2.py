#!/usr/bin/env python3
"""Second generator: forum, feedback, and news-detail pages."""
import pathlib
import gen_pages as G

V2 = pathlib.Path(__file__).parent / "v2"

# --------------------------------------------------------------- FORUM -------
G.PAGES["forum.html"] = dict(
    title="Community Forum — Balochistan Forest &amp; Wildlife",
    desc="Ask questions, share field observations and discuss conservation with the department and other visitors.",
    body=G.dhero("Media / Forum", "Community forum",
                 "A place to ask questions, share field observations and follow departmental replies. Posting is simulated in this demo — your thread appears instantly in the list.",
                 ["Open to everyone", "Moderated", "6 threads today"],
                 "forestry-nursery.jpg") + f"""
<section class="section">
  <div class="wrap-wide" style="display:grid;grid-template-columns:1.55fr .75fr;gap:clamp(22px,3.5vw,44px);align-items:start">
    <div>
      <div class="card" style="padding:clamp(20px,2.6vw,30px)">
        <span class="head2__kicker"><i>✎</i> Start a discussion</span>
        <form class="formgrid" data-forum style="margin-top:16px" novalidate>
          <div class="row2">
            <div class="fld"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" placeholder="e.g. Ayesha K." required><span class="err">Please add a name.</span></div>
            <div class="fld"><label for="f-topic">Topic</label>
              <select id="f-topic" name="topic"><option>Forests &amp; plantation</option><option>Wildlife</option>
              <option>Rangelands</option><option>Ecotourism</option><option>Policy &amp; law</option></select>
            </div>
          </div>
          <div class="fld"><label for="f-msg">Your question or observation</label><textarea id="f-msg" name="message" placeholder="What did you see, and where?" required></textarea><span class="err">Please write something first.</span></div>
          <div style="display:flex;gap:.7rem;flex-wrap:wrap;align-items:center">
            <button class="btn" type="submit">Post to forum</button>
            <span class="tiny muted">Moderated · replies within 3 working days · never share personal data</span>
          </div>
        </form>
      </div>

      <div class="fchips" data-filter-group="threads" style="margin:26px 0 18px">
        <button type="button" data-filter="all" aria-pressed="true">All threads</button>
        <button type="button" data-filter="forests" aria-pressed="false">Forests</button>
        <button type="button" data-filter="wildlife" aria-pressed="false">Wildlife</button>
        <button type="button" data-filter="policy" aria-pressed="false">Policy</button>
        <button type="button" data-filter="ecotourism" aria-pressed="false">Ecotourism</button>
      </div>

      <div class="threads" data-thread-list>
        <article class="thread" data-cat="policy">
          <div class="thread__head"><span class="avatar">SK</span><div><b>Sana K.</b><span>Quetta · 2 hours ago</span></div><span class="chip">Policy</span></div>
          <h3>Where can I read the draft Rangeland Policy 2026?</h3>
          <p>Is the consultation draft still open for comments, and who should comments be sent to?</p>
          <div class="thread__foot"><span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"><path d="M21 12a8 8 0 0 1-8 8H7l-4 3 1-5a8 8 0 1 1 17-6Z"/></svg> 4 replies</span><span class="answered">Answered by the department</span></div>
        </article>
        <article class="thread" data-cat="wildlife">
          <div class="thread__head"><span class="avatar">AH</span><div><b>Ahmed H.</b><span>Karachi · 5 hours ago</span></div><span class="chip">Wildlife</span></div>
          <h3>Markhor sighting near Hazarganji in November — is that normal?</h3>
          <p>Saw a group of four on the ridge at about 2,300 m. Sharing the location privately with the wildlife wing.</p>
          <div class="thread__foot"><span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"><path d="M21 12a8 8 0 0 1-8 8H7l-4 3 1-5a8 8 0 1 1 17-6Z"/></svg> 7 replies</span><span class="answered">Answered by the department</span></div>
        </article>
        <article class="thread" data-cat="forests">
          <div class="thread__head"><span class="avatar">MR</span><div><b>Mehwish R.</b><span>Ziarat · yesterday</span></div><span class="chip">Forests</span></div>
          <h3>How do I request juniper saplings for a school plantation?</h3>
          <p>Our school has space for about 60 saplings and a caretaker who can water them through the first summer.</p>
          <div class="thread__foot"><span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"><path d="M21 12a8 8 0 0 1-8 8H7l-4 3 1-5a8 8 0 1 1 17-6Z"/></svg> 2 replies</span></div>
        </article>
        <article class="thread" data-cat="ecotourism">
          <div class="thread__head"><span class="avatar">BZ</span><div><b>Bilal Z.</b><span>Gwadar · 2 days ago</span></div><span class="chip">Ecotourism</span></div>
          <h3>Camping at Hingol in December — what permit do I need?</h3>
          <p>Planning a two-night trip with three friends. Which office issues the permit and how far in advance?</p>
          <div class="thread__foot"><span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"><path d="M21 12a8 8 0 0 1-8 8H7l-4 3 1-5a8 8 0 1 1 17-6Z"/></svg> 5 replies</span><span class="answered">Answered by the department</span></div>
        </article>
        <article class="thread" data-cat="forests">
          <div class="thread__head"><span class="avatar">NB</span><div><b>Nadia B.</b><span>Loralai · 3 days ago</span></div><span class="chip">Forests</span></div>
          <h3>Chilghoza cone collection — are there new rules this season?</h3>
          <p>Villagers are asking whether the collection window has changed and whether a permit fee applies.</p>
          <div class="thread__foot"><span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"><path d="M21 12a8 8 0 0 1-8 8H7l-4 3 1-5a8 8 0 1 1 17-6Z"/></svg> 3 replies</span></div>
        </article>
      </div>
    </div>

    <aside>
      <div class="card" style="padding:22px">
        <span class="chip chip--accent">Guidelines</span>
        <h3 style="font-size:1.02rem;margin-top:.7rem">Before you post</h3>
        <ul class="checklist" style="margin-top:12px">
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span>Be specific about the district and habitat type.</span></li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span>Never post exact locations of threatened species or nests.</span></li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span>Report wildlife crime through the contact page, not here.</span></li>
        </ul>
      </div>
      <div class="card" style="margin-top:16px;padding:22px">
        <span class="chip">Popular</span>
        <div class="dl" style="margin-top:12px">
          <a class="dl__row" style="padding:11px" href="downloads.html"><span><b>Draft Rangeland Policy</b><small>Downloads</small></span></a>
          <a class="dl__row" style="padding:11px" href="dept-wildlife.html"><span><b>Protected-area register</b><small>Wildlife wing</small></span></a>
          <a class="dl__row" style="padding:11px" href="ecotourism.html"><span><b>Visit rules &amp; permits</b><small>Ecotourism</small></span></a>
        </div>
      </div>
      <div class="card" style="margin-top:16px;padding:22px">
        <b style="font-size:.95rem">Need a direct answer?</b>
        <p class="small muted" style="margin-top:.4rem">Use the contact form or the feedback page for anything that needs an official reply.</p>
        <a class="btn btn--sm" style="margin-top:12px" href="contact.html">Contact the department</a>
      </div>
    </aside>
  </div>
</section>
""",
)

# ------------------------------------------------------------ FEEDBACK ------
G.PAGES["feedback.html"] = dict(
    title="Feedback &amp; Grievance — Balochistan Forest &amp; Wildlife",
    desc="Rate this portal and submit feedback, suggestions or a grievance to the department.",
    body=G.dhero("Media / Feedback", "Feedback &amp; grievance",
                 "Tell us what works, what does not, and what is missing. Grievances are routed to the relevant wing.",
                 ["2 minutes", "Anonymous option", "Tracked reference"],
                 "hero-documents.jpg") + f"""
<section class="section">
  <div class="wrap-wide" style="display:grid;grid-template-columns:1.2fr .8fr;gap:clamp(24px,4vw,52px);align-items:start">
    <div class="card" style="padding:clamp(22px,3vw,36px)">
      <span class="head2__kicker"><i>★</i> Your feedback</span>
      <h2 style="margin-top:14px;font-size:clamp(1.3rem,2.2vw,1.7rem);font-family:var(--font-display);font-weight:600">How was this portal?</h2>
      <form class="formgrid" data-form style="margin-top:20px" novalidate>
        <div class="fld"><label>Overall rating</label>
          <div class="rate" data-rate role="radiogroup" aria-label="Rating out of five">
            <button type="button" role="radio" aria-checked="false" aria-label="1 star"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m12 3 2.7 5.8 6.3.8-4.6 4.4 1.2 6.2L12 17.3 6.4 20.2l1.2-6.2L3 9.6l6.3-.8Z"/></svg></button>
            <button type="button" role="radio" aria-checked="false" aria-label="2 stars"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m12 3 2.7 5.8 6.3.8-4.6 4.4 1.2 6.2L12 17.3 6.4 20.2l1.2-6.2L3 9.6l6.3-.8Z"/></svg></button>
            <button type="button" role="radio" aria-checked="false" aria-label="3 stars"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m12 3 2.7 5.8 6.3.8-4.6 4.4 1.2 6.2L12 17.3 6.4 20.2l1.2-6.2L3 9.6l6.3-.8Z"/></svg></button>
            <button type="button" role="radio" aria-checked="false" aria-label="4 stars"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m12 3 2.7 5.8 6.3.8-4.6 4.4 1.2 6.2L12 17.3 6.4 20.2l1.2-6.2L3 9.6l6.3-.8Z"/></svg></button>
            <button type="button" role="radio" aria-checked="false" aria-label="5 stars"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m12 3 2.7 5.8 6.3.8-4.6 4.4 1.2 6.2L12 17.3 6.4 20.2l1.2-6.2L3 9.6l6.3-.8Z"/></svg></button>
            <span class="rate__label" data-rate-label>Tap to rate</span>
          </div>
        </div>
        <div class="row2">
          <div class="fld"><label for="fb-type">Type</label>
            <select id="fb-type" name="type"><option>General feedback</option><option>Suggestion</option>
            <option>Grievance</option><option>Report an error on this site</option><option>Request a document</option></select>
          </div>
          <div class="fld"><label for="fb-name">Name <span class="hint">(optional)</span></label><input id="fb-name" name="name" type="text" placeholder="Anonymous is fine" autocomplete="name"></div>
        </div>
        <div class="fld"><label for="fb-email">Email <span class="hint">(optional — needed for a reply)</span></label><input id="fb-email" name="email" type="email" placeholder="you@example.com" autocomplete="email"><span class="err">Please enter a valid email address.</span></div>
        <div class="fld"><label for="fb-msg">Your feedback</label><textarea id="fb-msg" name="message" placeholder="Be as specific as you can — which page, which section." required></textarea><span class="err">Please write your feedback.</span></div>
        <div style="display:flex;gap:.7rem;flex-wrap:wrap"><button class="btn" type="submit">Submit feedback</button><a class="btn btn--ghost" href="contact.html">Formal grievance</a></div>
      </form>
      <div class="receipt" data-receipt style="margin-top:18px">
        <b>Thank you — feedback recorded ✓</b>
        <p>Your reference is <code data-ref>BFWD-00000</code>. In the live deployment this would be logged and routed to the relevant wing.</p>
      </div>
    </div>

    <div>
      <div class="card" style="padding:22px">
        <span class="chip">What we do with it</span>
        <ul class="checklist" style="margin-top:14px">
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span>Site errors are fixed by the communications desk.</span></li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span>Grievances go to the wing responsible, with a reference number.</span></li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span>Document requests are published under Downloads.</span></li>
        </ul>
      </div>
      <div class="card" style="margin-top:16px;padding:22px">
        <span class="chip chip--accent">Urgent</span>
        <h3 style="font-size:1rem;margin-top:.7rem">Reporting wildlife crime</h3>
        <p class="small muted" style="margin-top:.4rem">Do not use this form. Call the helpline or use the contact page so the report reaches enforcement immediately.</p>
        <a class="btn btn--sm" style="margin-top:12px" href="contact.html">Contact enforcement</a>
      </div>
    </div>
  </div>
</section>
""",
)

# --------------------------------------------------------- NEWS DETAIL -------
def narticle(kicker, title, date, where, img, paras, highlights, next_href, next_title):
    hl = "".join(f"<li>{h}</li>" for h in highlights)
    body = "".join(f"<p>{p}</p>" for p in paras)
    return G.dhero(kicker, title, "", [], img).replace('<div class="dhero__facts"></div>', "") + f"""
<section class="section">
  <div class="wrap-wide" style="display:grid;grid-template-columns:1.35fr .65fr;gap:clamp(24px,4vw,52px);align-items:start">
    <article class="prose">
      <div class="post__meta" style="margin-bottom:18px"><span>{date}</span><i></i><span>{where}</span><i></i><span>Department media desk</span></div>
      {body}
      <h2>Key points</h2>
      <ul>{hl}</ul>
      <div class="card" style="margin-top:26px">
        <b style="font-size:.95rem">Related on this site</b>
        <div style="display:flex;gap:.6rem;flex-wrap:wrap;margin-top:12px">
          <a class="btn btn--ghost btn--sm" href="news.html">← All news</a>
          <a class="btn btn--ghost btn--sm" href="downloads.html">Documents</a>
          <a class="btn btn--ghost btn--sm" href="contact.html">Media enquiries</a>
        </div>
      </div>
    </article>
    <aside>
      <div class="card" style="padding:22px">
        <span class="chip">Next</span>
        <h3 style="font-size:1rem;margin-top:.7rem"><a href="{next_href}" style="text-decoration:none;color:inherit">{next_title}</a></h3>
        <a class="link-arrow" style="margin-top:.7rem" href="{next_href}">Read next</a>
      </div>
      <div class="card" style="margin-top:16px;padding:22px">
        <span class="chip">Press</span>
        <p class="small muted" style="margin-top:.5rem">Media enquiries: <a href="mailto:info@forest.balochistan.gov.pk" style="color:var(--brand);font-weight:600">info@forest.balochistan.gov.pk</a></p>
      </div>
    </aside>
  </div>
</section>"""


G.PAGES["news-rangeland-policy.html"] = dict(
    title="Rangeland Policy 2026–2035 validated — News",
    desc="Provincial workshop validates the Draft Balochistan Rangeland Policy 2026–2035.",
    body=narticle("News / Policy", "Validation of Draft Balochistan Rangeland Policy 2026–2035", "23 November 2026", "Quetta",
        "poster-rangeland.jpg",
        ["A one-day provincial workshop for the technical validation of the Draft Balochistan Rangeland "
         "Policy 2026–2035 was held on 17 November 2026 at Pishin Stop, Quetta. The event brought together "
         "the Forest &amp; Wildlife Department secretariat, its attached departments, district "
         "administrations, development partners and pastoral community representatives.",
         "Participants reviewed the draft's strategic pillars — restoration, governance, water management, "
         "livelihoods and finance — and recommended that rotational grazing arrangements be formalised "
         "through written community agreements, and that water-point management be planned so that grazing "
         "pressure is spread more evenly across the range.",
         "The consultation process began on 5 October 2026 with a multi-stakeholder consultation in Quetta, "
         "followed by publication of the draft for review on 14 October. Following technical validation, the "
         "policy proceeds toward formal notification."],
        ["Provincial validation held 17 November 2026 at Pishin Stop, Quetta.",
         "Five strategic pillars: restoration, governance, water, livelihoods and finance.",
         "Recommendation to formalise rotational grazing through written agreements.",
         "Policy horizon covers 2026 to 2035.",
         "Notification and implementation guidelines expected next."],
        "news-cop31.html", "Balochistan Carbon Offset Project at COP31"))

G.PAGES["news-cop31.html"] = dict(
    title="BCOP at COP31 Antalya — News",
    desc="The department presents Balochistan's climate resilience work at COP31 in Antalya, Türkiye.",
    body=narticle("News / Climate", "Balochistan Carbon Offset Project at COP31", "8 November 2026", "Antalya · Türkiye",
        "poster-hingol.jpg",
        ["As global leaders gathered in Antalya for the 31st Conference of the Parties, the Balochistan "
         "Forest &amp; Wildlife Department highlighted provincial climate resilience efforts under the "
         "Balochistan Carbon Offset Project (BCOP).",
         "The provincial case is stark: Balochistan carries roughly 44% of Pakistan's landmass with a "
         "fraction of its water. Its juniper forests store centuries of carbon, and its rangelands regulate "
         "water for millions of hectares of catchment. Protecting standing forest is the province's most "
         "cost-effective mitigation option.",
         "The department's ask at COP31 was threefold: finance for the protection of standing juniper and "
         "rangeland cover, technical support for measurement, reporting and verification, and recognition of "
         "rangelands within international climate finance mechanisms."],
        ["Provincial case study presented at COP31, Antalya, Türkiye.",
         "BCOP builds provincial carbon accounting and offset readiness.",
         "110,000 hectares of standing juniper form the province's largest carbon store.",
         "Request for finance, MRV support and recognition of rangelands."],
        "news-quetta-green.html", "A step toward green spaces and eco-tourism in Quetta"))

G.PAGES["news-quetta-green.html"] = dict(
    title="Green spaces and eco-tourism in Quetta — News",
    desc="Secretary Forests reviews development works at the Wildlife Office and Family Park in Quetta.",
    body=narticle("News / Visit", "A step toward green spaces and eco-tourism in Quetta", "14 October 2026", "Quetta",
        "thumb-ecotourism.jpg",
        ["The Secretary, Forest &amp; Wildlife, visited the Wildlife Office and the Family Park in Quetta to "
         "review ongoing development works and the arrangements made for visitors.",
         "The visit focused on the quality of public green space in the provincial capital, the condition of "
         "facilities at the family park, and the scope for developing eco-tourism infrastructure that "
         "generates revenue for conservation while remaining accessible to families.",
         "Officers were directed to prioritise maintenance, safety and planting of indigenous shade species, "
         "and to coordinate with the divisional office on the next phase of works."],
        ["Review of development works at the Wildlife Office and Family Park.",
         "Emphasis on public green space quality in Quetta.",
         "Direction to plant indigenous shade species and prioritise maintenance.",
         "Eco-tourism infrastructure to be developed as a conservation revenue stream."],
        "news-rangeland-policy.html", "Rangeland Policy 2026–2035 validated"))

count = 0
for name, meta in G.PAGES.items():
    (V2 / name).write_text(G.SHELL.format(title=meta["title"], desc=meta["desc"], body=meta["body"]), encoding="utf-8")
    count += 1
print(f"generated {count} pages total")
