#!/usr/bin/env python3
"""Generates the downloadable PDF library for v2 into v2/downloads/."""
import pathlib
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, KeepTogether)

OUT = pathlib.Path(__file__).parent / "v2" / "downloads"
OUT.mkdir(parents=True, exist_ok=True)

BRAND = colors.HexColor("#0e8a5f")
INK = colors.HexColor("#10231c")
MUTED = colors.HexColor("#5d6f68")
LINE = colors.HexColor("#d5e0da")
OCHRE = colors.HexColor("#c3a05c")

ss = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=ss["Title"], fontName="Times-Bold", fontSize=23, leading=27,
                    textColor=INK, alignment=0, spaceAfter=2)
KICK = ParagraphStyle("KICK", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=7.6,
                      leading=10, textColor=BRAND, spaceAfter=7)
LEAD = ParagraphStyle("LEAD", parent=ss["Normal"], fontName="Helvetica", fontSize=9.6, leading=14,
                      textColor=MUTED, spaceAfter=10)
H2 = ParagraphStyle("H2", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=10.5,
                    leading=14, textColor=INK, spaceBefore=9, spaceAfter=4)
BODY = ParagraphStyle("BODY", parent=ss["Normal"], fontName="Helvetica", fontSize=8.9, leading=13.4,
                      textColor=colors.HexColor("#26382f"), spaceAfter=6)
BUL = ParagraphStyle("BUL", parent=BODY, leftIndent=11, bulletIndent=2, spaceAfter=3.4)
SMALL = ParagraphStyle("SMALL", parent=BODY, fontSize=7.6, leading=10.4, textColor=MUTED)


def footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setStrokeColor(LINE); canvas.setLineWidth(0.7)
    canvas.line(20 * mm, 16 * mm, w - 20 * mm, 16 * mm)
    canvas.setFont("Helvetica-Bold", 6.9); canvas.setFillColor(INK)
    canvas.drawString(20 * mm, 11.4 * mm, "BALOCHISTAN FOREST & WILDLIFE DEPARTMENT")
    canvas.setFont("Helvetica", 6.9); canvas.setFillColor(MUTED)
    canvas.drawString(20 * mm, 7.6 * mm, "Government of Balochistan · Guardian of Forests, Combating Climate Change")
    canvas.drawRightString(w - 20 * mm, 11.4 * mm, doc.title_text)
    canvas.setFillColor(BRAND)
    canvas.rect(0, h - 5 * mm, w, 5 * mm, stroke=0, fill=1)
    canvas.restoreState()


def build(filename, kicker, title, lead, blocks, title_text=None):
    path = OUT / filename
    doc = BaseDocTemplate(str(path), pagesize=A4,
                          leftMargin=20 * mm, rightMargin=20 * mm,
                          topMargin=20 * mm, bottomMargin=21 * mm,
                          title=title, author="Balochistan Forest & Wildlife Department",
                          subject=kicker)
    doc.title_text = (title_text or title)[:52]
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=footer)])

    story = [Paragraph(kicker.upper(), KICK), Paragraph(title, H1), Spacer(1, 3 * mm),
             Paragraph(lead, LEAD)]
    story.append(Table([[""]], colWidths=[doc.width], rowHeights=[1.1],
                       style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), OCHRE)])))
    story.append(Spacer(1, 6 * mm))

    for b in blocks:
        kind = b[0]
        if kind == "h2":
            story.append(Paragraph(b[1], H2))
        elif kind == "p":
            story.append(Paragraph(b[1], BODY))
        elif kind == "ul":
            for item in b[1]:
                story.append(Paragraph(item, BUL, bulletText="•"))
            story.append(Spacer(1, 2 * mm))
        elif kind == "table":
            head, rows, widths = b[1], b[2], b[3]
            data = [[Paragraph(f"<b>{c}</b>", SMALL) for c in head]]
            for r in rows:
                data.append([Paragraph(c, SMALL) for c in r])
            t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1)
            t.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#eaf3ee")),
                ("TEXTCOLOR", (0, 0), (-1, 0), INK),
                ("GRID", (0, 0), (-1, -1), 0.5, LINE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]))
            story.append(Spacer(1, 1 * mm)); story.append(t); story.append(Spacer(1, 4 * mm))
        elif kind == "note":
            box = Table([[Paragraph(b[1], SMALL)]], colWidths=[doc.width])
            box.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f3f7f4")),
                ("BOX", (0, 0), (-1, -1), 0.5, LINE),
                ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]))
            story.append(Spacer(1, 2 * mm)); story.append(box); story.append(Spacer(1, 4 * mm))

    doc.build(story)
    return path, path.stat().st_size


DISCLAIMER = ("note", "This document is part of a front-end redesign demonstration for the Balochistan "
                      "Forest &amp; Wildlife Department website. Figures and provisions are reproduced for "
                      "layout and content-structure purposes; the officially notified texts prevail.")

DOCS = []

DOCS.append(("wildlife-act-2014.pdf", "Primary legislation", "Balochistan Wildlife Act, 2014",
  "An Act to provide for the protection, preservation, management and conservation of wildlife and "
  "biodiversity in the Province of Balochistan.",
  [("h2", "Chapter I — Preliminary"),
   ("p", "1. <b>Short title, extent and commencement.</b> (1) This Act may be called the Balochistan Wildlife "
         "Act, 2014. (2) It extends to the whole of the Province of Balochistan. (3) It shall come into force "
         "at once."),
   ("p", "2. <b>Definitions.</b> In this Act, unless there is anything repugnant in the subject or context — "
         "(a) &quot;animal&quot; means any vertebrate or invertebrate creature; (b) &quot;biodiversity&quot; means the "
         "variability among living organisms from all sources including terrestrial, marine and other aquatic "
         "ecosystems; (c) &quot;protected area&quot; means a national park, wildlife sanctuary, game reserve, "
         "community game reserve or other area notified under this Act."),
   ("h2", "Chapter II — Protected Areas"),
   ("p", "3. <b>Declaration of protected areas.</b> The Government may, by notification in the official "
         "Gazette, declare any area to be a national park, wildlife sanctuary or game reserve where it "
         "considers such declaration necessary for the protection and conservation of wildlife."),
   ("ul", ["National parks are managed primarily for ecosystem protection and scientific study.",
           "Wildlife sanctuaries prohibit the killing or capture of wildlife, subject to limited exceptions.",
           "Game reserves permit regulated hunting of specified species under licence and outside closed seasons.",
           "Community game reserves are managed in partnership with local communities."]),
   ("h2", "Chapter III — Protection of Wildlife"),
   ("p", "4. <b>Prohibition of hunting.</b> No person shall hunt any wildlife except as permitted under this "
         "Act and the rules made thereunder."),
   ("p", "5. <b>Closed season.</b> The Government may, by notification, specify a closed season for any "
         "species, during which hunting shall be prohibited."),
   ("table", ["Designation", "Count in Balochistan", "Legal basis"], [
       ["National parks", "3", "Section 3, Wildlife Act 2014"],
       ["Wildlife sanctuaries", "14", "Section 3, Wildlife Act 2014"],
       ["Game reserves", "7", "Section 3, Wildlife Act 2014"],
       ["Community game reserves", "8", "Section 3, Wildlife Act 2014"],
       ["Marine protected areas", "1 (Astola)", "Wildlife Act 2014"],
       ["Ramsar wetlands", "5", "Ramsar Convention, 1971"],
   ], [45, 45, 80]),
   ("h2", "Chapter IV — Enforcement"),
   ("p", "6. <b>Powers of officers.</b> Officers authorised by the Government may enter and inspect any "
         "place, seize wildlife or wildlife products, and arrest persons reasonably suspected of an offence "
         "under this Act."),
   ("p", "7. <b>Penalties.</b> Contravention of this Act is punishable with fine, imprisonment, or both, as "
         "provided in the Schedule."),
   DISCLAIMER],
  ))

DOCS.append(("wildlife-rules-2015.pdf", "Operational rules", "Balochistan Wildlife Protection Rules, 2015",
  "Rules framed under the Balochistan Wildlife Act, 2014 for the licensing, permitting and management of "
  "wildlife and protected areas.",
  [("h2", "Part I — Licensing"),
   ("p", "1. Every application for a hunting licence shall be made in the prescribed form to the "
         "authorised officer, accompanied by the prescribed fee and proof of identity."),
   ("p", "2. A licence shall specify the species, the area, the number of animals and the period for which "
         "it is valid, and shall be non-transferable."),
   ("h2", "Part II — Protected Area Permits"),
   ("table", ["Permit", "Issuing authority", "Validity"], [
       ["Entry permit (sanctuary)", "Wildlife Warden", "Single visit / date specific"],
       ["Camping permit", "Conservator, Wildlife", "Maximum 7 days"],
       ["Research permit", "Secretary, Forest &amp; Wildlife", "Project duration"],
       ["Film / drone permit", "Secretary, Forest &amp; Wildlife", "Maximum 30 days"],
       ["Wildlife export NOC", "Secretary / Federal authority", "Case specific"],
   ], [50, 60, 60]),
   ("h2", "Part III — Enforcement Procedure"),
   ("ul", ["Seizure of wildlife or wildlife products requires a written inventory signed by two witnesses.",
           "Confiscated live animals are released in suitable habitat in the presence of a committee.",
           "Prosecution is initiated before the competent court within the statutory period."]),
   ("h2", "Part IV — Community Reserves"),
   ("p", "Community game reserves are notified on the basis of a written agreement with the concerned "
         "community, defining boundaries, management responsibilities and benefit-sharing arrangements."),
   DISCLAIMER],
  ))

DOCS.append(("rules-of-business.pdf", "Administrative framework", "Rules of Business — Forest & Wildlife Department",
  "Allocation of functions between the Secretariat of the Forest &amp; Wildlife Department and its attached "
  "departments, and delegation of administrative and financial powers.",
  [("h2", "1. Allocation of business"),
   ("table", ["Function", "Secretariat", "Attached department"], [
       ["Policy and legislation", "Responsible", "Assists"],
       ["Budget and PSDP schemes", "Responsible", "Assists"],
       ["Technical sanction", "Concurrence", "Responsible"],
       ["Plantation and nursery operations", "Overall control", "Responsible"],
       ["Protected area management", "Administrative control", "Responsible"],
       ["Establishment matters", "Responsible", "Assists"],
   ], [55, 55, 55]),
   ("h2", "2. Attached departments"),
   ("ul", ["Forestry Wing — forests, nurseries, plantations, protection.",
           "Wildlife Wing — protected areas, species conservation, enforcement.",
           "Soil Conservation — watershed treatment, rangelands, works."]),
   ("h2", "3. Delegation of financial powers"),
   ("table", ["Authority", "Indicative limit", "Matters"], [
       ["Secretary", "Full departmental budget", "Policy, new schemes, foreign-funded projects"],
       ["Chief Conservator", "Up to scheme ceiling", "Technical sanction, working plans"],
       ["Conservator", "Divisional ceiling", "Works approval, contract awards"],
       ["DFO / Wildlife Warden", "Local ceiling", "Field works, permits, enforcement"],
   ], [40, 45, 85]),
   DISCLAIMER],
  ))

DOCS.append(("rangeland-policy-2026.pdf", "Policy — consultation draft", "Draft Balochistan Rangeland Policy 2026–2035",
  "A ten-year framework for the restoration, sustainable use and community-based management of the "
  "rangelands of Balochistan. Technically validated at a provincial workshop on 17 November 2026.",
  [("h2", "1. Context"),
   ("p", "Rangelands cover the greater part of Balochistan's surface area and underpin pastoral "
         "livelihoods, wildlife habitat and watershed function. Long-term pressures include overgrazing, "
         "fuelwood collection, drought and the loss of traditional grazing management."),
   ("h2", "2. Vision"),
   ("p", "Productive, resilient rangelands that sustain pastoral livelihoods, biodiversity and water "
         "resources, managed jointly by communities and the state."),
   ("h2", "3. Objectives"),
   ("ul", ["Halt and reverse the decline in rangeland productivity and ground cover.",
           "Introduce rotational grazing and resting periods agreed with communities.",
           "Distribute grazing pressure through planned water-point management.",
           "Recognise and formalise customary pastoral institutions.",
           "Link rangeland restoration to carbon and biodiversity finance."]),
   ("h2", "4. Strategic pillars"),
   ("table", ["Pillar", "Intervention", "Indicator"], [
       ["Restoration", "Reseeding, enclosures, soil and water conservation", "Ground cover %"],
       ["Governance", "Community range management committees", "Committees notified"],
       ["Water", "Water-point development and management", "Water points rehabilitated"],
       ["Livelihoods", "Forage, livestock productivity, non-timber products", "Household income"],
       ["Finance", "Carbon and biodiversity markets", "Projects developed"],
   ], [35, 75, 60]),
   ("h2", "5. Consultation record"),
   ("ul", ["5 October 2026 — multi-stakeholder consultation, Quetta.",
           "14 October 2026 — draft published for review.",
           "17 November 2026 — provincial validation workshop, Pishin Stop, Quetta."]),
   DISCLAIMER],
  ))

DOCS.append(("wildlife-policy-2020.pdf", "Adopted policy", "Balochistan Wildlife Conservation Policy 2020",
  "Provincial policy framework for wildlife conservation, protected area management and community "
  "participation in Balochistan.",
  [("h2", "Policy goals"),
   ("ul", ["Secure representative coverage of all major ecosystems within the protected area network.",
           "Recover populations of threatened and endemic species, including the Chiltan markhor.",
           "Establish marine and coastal conservation, including Pakistan's first marine protected area.",
           "Expand community-based conservation and benefit sharing.",
           "Strengthen enforcement capacity and wildlife crime response."]),
   ("h2", "Implementation instruments"),
   ("table", ["Instrument", "Purpose"], [
       ["Protected area notifications", "Legal security for key habitats"],
       ["Management plans", "Site-level operational planning"],
       ["Species recovery plans", "Targeted action for threatened species"],
       ["Community agreements", "Joint management and benefit sharing"],
   ], [65, 105]),
   DISCLAIMER],
  ))

DOCS.append(("juniper-pci.pdf", "PC-I summary", "Multi-Sectoral Juniper Conservation — Project Summary",
  "Rs 493.166 million over seven years across Ziarat, Quetta, Loralai, Pishin and Sibi to protect the "
  "world's second-largest juniper forest.",
  [("h2", "At a glance"),
   ("table", ["Parameter", "Detail"], [
       ["Total cost", "Rs 493.166 million"],
       ["Duration", "7 years"],
       ["Districts", "Ziarat, Quetta, Loralai, Pishin, Sibi"],
       ["Ground cover target", "40,000+ acres"],
       ["Soil &amp; water works", "2 million cft"],
       ["Forest type", "Juniperus excelsa dominated"],
   ], [55, 115]),
   ("h2", "Components"),
   ("ul", ["Protection and enclosure of priority juniper blocks.",
           "Assisted natural regeneration and nursery production of juniper stock.",
           "Soil and water conservation works in juniper watersheds.",
           "Fuelwood pressure reduction — efficient stoves and alternative energy pilots.",
           "Community participation and joint management arrangements.",
           "Monitoring, evaluation and applied research."]),
   DISCLAIMER],
  ))

DOCS.append(("tbttp-brief.pdf", "Scheme brief", "Upscaling Green Pakistan Programme — Forestry Component",
  "Scheme brief for the TBTTP forestry component: nursery development, plantation, protection and "
  "community mobilisation across all divisions of Balochistan.",
  [("h2", "Scope"),
   ("table", ["Component", "Description"], [
       ["Nursery development", "Upgrading and expanding departmental nurseries"],
       ["Plantation", "Block, avenue and farm forestry"],
       ["Protection", "Check posts, patrols, fencing of priority blocks"],
       ["Community mobilisation", "Sapling distribution and village organisations"],
       ["Monitoring", "Survival counts and physical verification"],
   ], [55, 115]),
   ("h2", "Delivery"),
   ("p", "Works are executed through divisional formations under the technical supervision of the "
         "Forestry Wing, with survival measured site by site and reported annually."),
   DISCLAIMER],
  ))

DOCS.append(("plantation-summary.pdf", "Achievement summary", "Plantation Achievement Summary",
  "Division-wise plantation and nursery achievement summary for the current reporting period.",
  [("h2", "Division-wise figures (indicative)"),
   ("table", ["Division", "Saplings raised", "Plantation (ha)", "Survival %"], [
       ["Quetta", "2,410,000", "620", "78"],
       ["Ziarat", "1,880,000", "410", "82"],
       ["Kalat", "2,150,000", "540", "74"],
       ["Makran", "1,640,000", "380", "69"],
       ["Zhob", "2,020,000", "470", "76"],
       ["Loralai", "1,730,000", "430", "72"],
       ["Provincial nurseries", "3,570,000", "—", "—"],
   ], [40, 45, 45, 40]),
   ("note", "Figures are illustrative for this redesign and must be replaced with verified divisional "
            "returns before publication.")],
  ))

DOCS.append(("annual-report-2025-26.pdf", "Annual report", "Departmental Annual Report 2025–26",
  "Programme delivery, plantation achievement, protected area management and institutional development "
  "during the reporting year.",
  [("h2", "Highlights"),
   ("ul", ["Rangeland Policy 2026–2035 drafted, consulted and technically validated.",
           "Provincial climate resilience work presented at COP31 in Antalya.",
           "Juniper conservation project advanced across five districts.",
           "Wildlife Wing consolidated as an attached department.",
           "Expansion of nursery capacity in the southern divisions."]),
   ("h2", "Protected area network"),
   ("table", ["Category", "Number"], [
       ["National parks", "3"], ["Wildlife sanctuaries", "14"], ["Game reserves", "7"],
       ["Community game reserves", "8"], ["Ramsar wetlands", "5"], ["Marine protected areas", "1"],
   ], [80, 40]),
   ("h2", "Outlook"),
   ("p", "The coming year prioritises survival verification of plantations, notification of the rangeland "
         "policy, and operationalisation of carbon accounting capacity within the department."),
   DISCLAIMER],
  ))

DOCS.append(("rangeland-validation.pdf", "Workshop report", "Rangeland Policy Validation Workshop — Report",
  "Report of the one-day provincial workshop for technical validation of the Draft Balochistan Rangeland "
  "Policy 2026–2035, held on 17 November 2026 at Pishin Stop, Quetta.",
  [("h2", "Participation"),
   ("ul", ["Forest &amp; Wildlife Department — Secretariat and attached departments.",
           "District administrations of the rangeland districts.",
           "Development partners and technical wings.",
           "Pastoral and community representatives."]),
   ("h2", "Key recommendations"),
   ("table", ["Theme", "Recommendation"], [
       ["Grazing", "Formalise rotational grazing with written community agreements"],
       ["Water", "Rehabilitate and manage water points to spread grazing pressure"],
       ["Institutions", "Notify community range management committees"],
       ["Finance", "Develop carbon and biodiversity finance pilots"],
       ["Monitoring", "Adopt common rangeland condition indicators"],
   ], [40, 130]),
   DISCLAIMER],
  ))

DOCS.append(("bcop-concept.pdf", "Concept note", "Balochistan Carbon Offset Project — Concept Note",
  "Provincial carbon accounting, offset readiness and climate finance for forest and rangeland restoration.",
  [("h2", "Rationale"),
   ("p", "Protecting standing forest is the province's most cost-effective mitigation option. Credible "
         "measurement, reporting and verification (MRV) allows that protection to be financed through "
         "carbon markets."),
   ("h2", "Components"),
   ("ul", ["Provincial forest and rangeland carbon baseline.",
           "In-house MRV capacity and procedures.",
           "Identification and screening of offset opportunities.",
           "Engagement in national and international climate processes."]),
   DISCLAIMER],
  ))

DOCS.append(("bcop-cop31.pdf", "Delegation brief", "COP31 Antalya — Provincial Case Study",
  "Balochistan's climate resilience case study presented at the 31st Conference of the Parties, Antalya, "
  "Türkiye, November 2026.",
  [("h2", "Message"),
   ("p", "Balochistan carries 44% of Pakistan's landmass with a fraction of its water. Its forests are "
         "not decorative — they are the soil and water infrastructure of the province."),
   ("h2", "Priorities presented"),
   ("ul", ["Finance for protection of standing juniper and rangeland cover.",
           "Technical support for MRV and carbon accounting.",
           "Recognition of rangelands in international climate finance.",
           "Partnerships on marine and coastal resilience in Makran."]),
   DISCLAIMER],
  ))

# ---- three service forms ----
DOCS.append(("tree-felling-application.pdf", "Service form", "Application for Tree Felling / Timber Transport",
  "Application form to be submitted to the Divisional Forest Officer for permission to fell trees or "
  "transport timber.",
  [("h2", "1. Applicant"),
   ("table", ["Field", "Entry"], [
       ["Full name", ""], ["CNIC", ""], ["Address", ""], ["Contact number", ""],
   ], [55, 115]),
   ("h2", "2. Property / site"),
   ("table", ["Field", "Entry"], [
       ["District / Tehsil", ""], ["Village", ""], ["Khasra number", ""],
       ["Area (acres)", ""], ["Number of trees", ""], ["Species", ""],
   ], [55, 115]),
   ("h2", "3. Purpose"),
   ("p", "☐ Domestic use &nbsp;&nbsp; ☐ Agricultural land preparation &nbsp;&nbsp; ☐ Disease / hazard removal "
         "&nbsp;&nbsp; ☐ Other: ______________________"),
   ("h2", "4. Declaration"),
   ("p", "I declare that the information provided above is correct and that no tree will be felled or "
         "transported without written permission."),
   ("table", ["Signature of applicant", "Date", "Office use only"], [["", "", ""]], [60, 40, 70]),
   DISCLAIMER],
  ))

DOCS.append(("visit-permit-request.pdf", "Service form", "Request for Visit / Camping Permission",
  "Request form for entry, research or camping inside a notified protected area.",
  [("h2", "1. Applicant"),
   ("table", ["Field", "Entry"], [["Full name", ""], ["CNIC / passport", ""], ["Contact number", ""],
                                  ["Email", ""]], [55, 115]),
   ("h2", "2. Visit details"),
   ("table", ["Field", "Entry"], [
       ["Protected area", ""], ["Purpose", ""], ["Number of persons", ""],
       ["Date from", ""], ["Date to", ""], ["Vehicle registration", ""],
   ], [55, 115]),
   ("h2", "3. Undertaking"),
   ("ul", ["No wildlife will be disturbed, captured or harmed.",
           "No litter will be left behind; all waste will be carried out.",
           "No fires will be lit except at designated places where permitted.",
           "Drone use requires a separate written permission."]),
   ("table", ["Signature", "Date", "For office use"], [["", "", ""]], [60, 40, 70]),
   DISCLAIMER],
  ))

DOCS.append(("sapling-requisition.pdf", "Service form", "Sapling Requisition Form",
  "Requisition form for free or subsidised saplings from a departmental nursery.",
  [("h2", "1. Requisition"),
   ("table", ["Field", "Entry"], [
       ["Name", ""], ["Organisation / village", ""], ["District", ""], ["Contact number", ""],
   ], [55, 115]),
   ("h2", "2. Requirement"),
   ("table", ["Species", "Quantity", "Planting site", "Planting month"], [
       ["", "", "", ""], ["", "", "", ""], ["", "", "", ""],
   ], [40, 30, 60, 40]),
   ("h2", "3. Commitment"),
   ("p", "The applicant commits to plant the saplings within the current planting season and to protect "
         "them from grazing and damage, and agrees to verification by departmental staff."),
   ("table", ["Signature", "Date", "Nursery in-charge"], [["", "", ""]], [60, 40, 70]),
   DISCLAIMER],
  ))

DOCS.append(("ziarat-unesco.pdf", "Nomination dossier", "Ziarat Juniper Forest — UNESCO Biosphere Reserve",
  "Summary of the nomination of the Ziarat juniper forest as a UNESCO biosphere reserve, designated in 2013.",
  [("h2", "Site"),
   ("table", ["Parameter", "Detail"], [
       ["Location", "Ziarat district, Balochistan"],
       ["Approximate area", "~110,000 hectares"],
       ["Dominant species", "Juniperus excelsa"],
       ["Designation", "UNESCO Biosphere Reserve (2013)"],
       ["Significance", "World's second-largest juniper forest; estimated tree ages of 2,000–5,000 years"],
   ], [50, 120]),
   ("h2", "Values"),
   ("ul", ["Ancient juniper forest of global ecological and scientific importance.",
           "Habitat for Balochistan black bear, markhor and associated highland species.",
           "Cultural landscape of the Pashtun highlands, including the Ziarat Residency.",
           "Watershed values for surrounding communities."]),
   DISCLAIMER],
  ))

total = 0
for d in DOCS:
    p, size = build(d[0], d[1], d[2], d[3], d[4], title_text=d[2])
    total += size
    print(f"{p.name:34s} {size/1024:6.1f} KB")
print(f"\n{len(DOCS)} PDFs, {total/1024/1024:.2f} MB total")
