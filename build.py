"""Generate the site's pages from the content below.

    python build.py

Everything that appears on more than one page (the sidebar, the publication
list, the software list) is defined once here, so the pages cannot drift apart.
No dependencies beyond the Python standard library. The generated .html files
are committed, so GitHub Pages serves them directly.
"""

from __future__ import annotations

import hashlib
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://rahamantaufiqur27.github.io/"
SCHOLAR = "https://scholar.google.com/citations?user=bqV1cgsAAAAJ"
GITHUB = "https://github.com/rahamantaufiqur27"
LINKEDIN = "https://www.linkedin.com/in/taufiqur-rahaman-30320730a"
UPDATED = "December 2026"

# The stylesheet link carries a fingerprint of its contents, so a browser that has an older
# copy cached fetches the new one as soon as the pages change.
STYLE_VERSION = hashlib.sha1((ROOT / "assets" / "style.css").read_bytes()).hexdigest()[:10]
PHOTO = "assets/img/taufiqur-rahaman.jpg"
PHOTO_VERSION = hashlib.sha1((ROOT / PHOTO).read_bytes()).hexdigest()[:10]

PAGES = [  # file, menu label, page title
    ("index.html", "Home", "About"),
    ("research.html", "Research", "Research"),
    ("publications.html", "Publications", "Publications"),
    ("software.html", "Software", "Research software"),
    ("cv.html", "CV", "Curriculum vitae"),
]

THEMES = {
    "monitoring": "Environmental monitoring",
    "treatment": "Water treatment",
    "xai": "Resilient and explainable infrastructure",
    "geospatial": "Geospatial risk",
}

ME = "<strong>Rahaman, T.</strong>"

# Numbered in order of publication; shown most recent first.
PUBLICATIONS = [
    dict(n=8, year=2026, theme="xai", short="Rahaman (2026a)",
         authors=ME,
         title="Explainable AI (XAI) digital twin framework for predictive failure detection and "
               "lifecycle management of U.S. drinking water treatment infrastructure",
         venue="American Journal of Data Science and Analytics", detail="7(6), 156–181"),
    dict(n=7, year=2026, theme="geospatial", short="Rahaman (2026b)",
         authors=ME,
         title="Satellite-integrated multi-hazard environmental risk assessment framework for "
               "mining-adjacent U.S. communities using InSAR and GIS",
         venue="Journal of Sustainable Development and Policy", detail="5(01), 110–135"),
    dict(n=6, year=2025, theme="monitoring", short="Rahaman (2025)",
         authors=ME,
         title="Smart environmental monitoring systems for air and water quality management",
         venue="American Journal of Advanced Technology and Engineering Solutions",
         detail="1(01), 1–19", doi="10.63125/a08zay47"),
    dict(n=5, year=2025, theme="xai", short="Yahia, Shahjalal &amp; Rahaman (2025)",
         authors=f"Yahia, A. K. M., Shahjalal, M., &amp; {ME}",
         title="AI-driven sustainable infrastructure: Smart materials for climate-resilient urban design",
         venue="American Journal of Advanced Technology and Engineering Solutions", detail="1(01)"),
    dict(n=4, year=2024, theme="treatment", short="Rahaman, Hossain &amp; Sathi (2024)",
         authors=f"{ME}, Hossain, M. I., &amp; Sathi, M. A.",
         title="Advanced filtration techniques in environmental engineering",
         venue="American Journal of Science and Learning for Development",
         detail="3(2), 22–32", doi="10.51699/ajsld.v3i2.3463"),
    dict(n=3, year=2024, theme="treatment", short="Rahaman et al. (2024)",
         authors=f"{ME}, Siddikui, A., Abid, A. A., &amp; Ahmed, Z.",
         title="Exploring the viability of circular economy in wastewater treatment plants: "
               "Energy recovery and resource reclamation",
         venue="Well Testing Journal", detail="33(S2), 433–454"),
    dict(n=2, year=2022, theme="geospatial", short="Rahaman &amp; Anokye (2022)",
         authors=f"{ME}, &amp; Anokye, A.",
         title="DinSAR and remote sensing based predictive modeling of ground subsidence induced "
               "by mineral extraction",
         venue="American Journal of Interdisciplinary Studies", detail="3(04), 691–729"),
    dict(n=1, year=2021, theme="xai", short="Rahaman &amp; Islam (2021)",
         authors=f"{ME}, &amp; Islam, M. S.",
         title="Study of shrinkage of concrete using normal weight and lightweight aggregate",
         venue="International Journal of Engineering Applied Sciences and Technology", detail="6(6)"),
]

SOFTWARE = [
    dict(slug="water-quality-data-integration", name="Water quality data integration",
         theme="monitoring", purpose="Combine USGS sensor data and EPA system records; grade sensor health",
         stack="Python, DuckDB, SQL", data="USGS NWIS, EPA ECHO", narrow=True,
         size=(1050, 900),
         text="A pipeline that brings U.S. Geological Survey sensor readings and EPA drinking-water "
              "system records into one layered warehouse, assigns a quality flag to every reading, "
              "fills short gaps with labelled estimates, grades sensor health, and exports GIS-ready "
              "layers.",
         findings=["In a ten-day run on Texas, 29 of 106 listed stations returned no data, and 14 "
                   "sensors were transmitting only the agency's no-data value.",
                   "A backtest on measured readings determined which gap-filling method suits "
                   "which parameter."],
         alt="Map of Texas water-quality stations by sensor health",
         caption="USGS continuous water-quality stations in Texas, graded by sensor health over "
                 "ten days in December 2026."),
    dict(slug="water-sensor-network-analytics", name="Water sensor network analytics",
         theme="monitoring", purpose="Place sensors, separate faults from events, schedule maintenance",
         stack="Python, WNTR/EPANET, SciPy (HiGHS), scikit-learn", data="EPANET Net3, USGS NWIS",
         size=(1500, 570),
         text="Three connected tools: exact sensor placement under a budget on EPANET networks, "
              "formulated as a mixed-integer program; a classifier that separates instrument faults "
              "from water-quality events in multi-parameter sonde records; and a crew-constrained "
              "maintenance scheduler weighted by the criticality of each sensor.",
         findings=["Five optimally placed sensors detect contamination in 6.4 hours on average, "
                   "against 12.0 hours for twelve placed at random.",
                   "On real sonde data with simulated disturbances, false event alarms caused by "
                   "instrument faults fall from 72% to 14%."],
         alt="Detection time and mass consumed against number of sensors",
         caption="Optimal, greedy and random sensor placement on the EPANET Net3 network across "
                 "184 contamination scenarios."),
    dict(slug="pfas-treatment-selector", name="PFAS treatment selector",
         theme="treatment", purpose="Compare carbon, ion exchange and reverse osmosis for PFAS",
         stack="Python", data="EPA 815-R-24-012, UCMR 5", size=(1500, 570),
         text="A screening tool for water systems over the federal PFAS limits. It compares granular "
              "activated carbon, ion exchange and reverse osmosis using EPA's published bed-life "
              "regressions and all 2,592 of EPA's published cost equations, under both the 2024 "
              "rule and the 2026 proposal.",
         findings=["Reproduces EPA's small-system cost-per-household table to within 1%.",
                   "On EPA's national monitoring data, the 2026 proposal changes the number of "
                   "systems needing treatment by fewer than 1 in 100."],
         alt="Screening cost per thousand gallons against plant size for three technologies",
         caption="Screening cost of PFAS treatment by technology and plant size at two levels of "
                 "total organic carbon, from EPA's cost curves."),
    dict(slug="water-system-compliance-risk", name="Water system compliance risk",
         theme="xai", purpose="Auditable risk score for drinking-water noncompliance",
         stack="Python, scikit-learn", data="EPA ECHO", size=(2250, 630),
         text="An auditable risk score for Safe Drinking Water Act noncompliance, evaluated on "
              "25,955 public water systems in eight states with each state held out in turn. Every "
              "score is accompanied by its reasons, and the reasons sum exactly to the score.",
         findings=["The transparent model gives up 0.005 AUC against a gradient-boosted benchmark.",
                   "No model predicts a first violation from compliance records alone, which is "
                   "the argument for observing the infrastructure directly."],
         alt="Violators found, calibration, and model coefficients",
         caption="Held-out performance, calibration, and the complete set of model coefficients."),
    dict(slug="air-quality-monitoring-gaps", name="Air quality monitoring gaps",
         theme="monitoring", purpose="Find where the regulatory PM2.5 network has gaps",
         stack="Python, pandas", data="EPA AirData, Census population estimates",
         size=(2250, 645),
         text="An analysis of the U.S. regulatory network for fine particulate matter: which "
              "counties have no monitor and how many people live in them, how many sites fail "
              "EPA's own data-completeness test, and how closely two monitors at the same site "
              "agree.",
         findings=["In 2024, 632 of 3,135 counties had a regulatory PM2.5 monitor; 103.6 million "
                   "people lived in counties without one.",
                   "At sites with two monitors, the annual means differ by a median of 10.5%, and "
                   "in 18% of pairs the two fall on opposite sides of the 2024 standard."],
         alt="County coverage by population, three-year averages by site, and collocated monitor pairs",
         caption="Coverage of the regulatory PM2.5 network by county size, three-year averages "
                 "against the 2024 standard, and agreement between collocated monitors."),
    dict(slug="wastewater-resource-recovery", name="Wastewater resource recovery",
         theme="treatment", purpose="Screen energy and nutrient recovery potential at treatment works",
         stack="Python, pandas", data="EPA NPDES export, EPA CHP Partnership (2011)",
         size=(2250, 645),
         text="A national inventory of 14,393 publicly owned treatment works built from EPA's "
              "discharge-permit records, with the digester-gas energy potential and the nitrogen "
              "and phosphorus load of each. Unit errors and stale permit versions in the records "
              "are detected and repaired.",
         findings=["Expected digester-gas capacity of 578 MW nationally, consistent with EPA's own "
                   "estimate of about 600 MW existing or feasible.",
                   "Forty-eight plants carry 26% of the national flow; the 10,412 plants under "
                   "1 MGD carry under 7%."],
         alt="Plants by size, share of national flow by size, and energy potential by state",
         caption="U.S. treatment works by size, where the flow is, and digester-gas energy "
                 "potential by state."),
    dict(slug="ground-subsidence-gnss", name="Ground subsidence from GNSS",
         theme="geospatial", purpose="Measure vertical land motion as ground truth for InSAR",
         stack="Python, NumPy", data="Nevada Geodetic Laboratory GNSS archive",
         size=(2250, 660),
         text="Robust vertical rates, uncertainties and changes over time from public GNSS station "
              "records, using the median of slopes between days one year apart so that seasonal "
              "cycles, equipment steps and outliers do not bias the trend. These station rates are "
              "what an InSAR subsidence map is calibrated against.",
         findings=["Of 94 long-record stations around Houston, 74 are sinking; the fastest at "
                   "19.8 mm a year, about 25 cm since 2014.",
                   "Rates agree with those published by the laboratory that produces the data "
                   "(correlation 0.987, median difference 0.56 mm a year)."],
         alt="Map of vertical rates, comparison with published rates, and one station's record",
         caption="Vertical land motion at 94 GNSS stations around Houston, the check against "
                 "published rates, and the fastest-sinking record."),
    dict(slug="water-network-digital-twin", name="Water network digital twin",
         theme="xai", purpose="Simulate pipe breaks, source outages and demand surges; rank critical pipes",
         stack="Python, WNTR, NetworkX", data="EPANET Net3 benchmark network",
         size=(2250, 645),
         text="A what-if engine for drinking water distribution networks. Given a hydraulic model "
              "and a scenario, it reports how much of the requested water still reaches customers, "
              "how many people are affected, and how long storage carries the system. Simulation "
              "is pressure-driven, so demand falls as pressure falls. A solver that kept "
              "delivering water to disconnected parts of the network was identified, replaced, "
              "and guarded against with a test.",
         findings=["On the Net3 benchmark, 30 of 117 pipes matter: closing any of the other 87 for "
                   "two days costs no service. The worst single failure removes 61% of supply.",
                   "Ranking pipes by diameter, by normal flow, or by whether they are the only route "
                   "finds at most six of the ten most damaging; the simulation is needed.",
                   "The network absorbs a 40% demand surge, then degrades quickly: at double "
                   "demand, 67,000 of 79,000 people are under-served."],
         alt="Service lost per pipe, service over time after losing a source, and service under demand surge",
         caption="Net3 benchmark: service lost when each pipe is closed, demand met after a source "
                 "is cut off, and service delivered as demand is scaled up."),
    dict(slug="extreme-rainfall-design", name="Extreme rainfall design depths",
         theme="xai", purpose="Estimate design-storm depths and test whether they have changed",
         stack="Python, NumPy, SciPy", data="NOAA GHCN-Daily, 467 stations",
         size=(2400, 690),
         text="Design-storm depths for drainage infrastructure, estimated from long-running U.S. "
              "weather stations with the generalized extreme value distribution, and compared "
              "between 1950&ndash;1987 and 1988&ndash;2025. Neighbouring stations share storms, so "
              "the significance test shuffles whole years across all stations together instead "
              "of treating each station as independent.",
         findings=["Across 358 stations in 48 states, the typical wettest day of the year became "
                   "3.5% wetter, a shift unlikely to be chance. The increase is an eastern one, "
                   "clearest in the Southeast (+7.6% in the 25-year depth).",
                   "A plain count of stations that went up gives p = 0.017; the test that respects "
                   "spatial dependence gives p = 0.11. The naive test overstates the evidence.",
                   "A single station&rsquo;s 25-year depth moved by 12.5% in one direction or the "
                   "other at the median, almost all of it sampling noise."],
         alt="Map of change in 25-year rainfall depth, histogram of station changes, and change by region",
         caption="Change in the 25-year daily rainfall depth between 1950&ndash;1987 and "
                 "1988&ndash;2025 at 358 stations, station by station and by region."),
    dict(slug="stream-salinity-trends", name="Stream salinity trends",
         theme="monitoring", purpose="Test long sensor records for rising or falling salinity",
         stack="Python, NumPy, pandas", data="USGS daily specific conductance, 111 sites",
         size=(2400, 690),
         text="Long-term trends in stream specific conductance, the most widely recorded measure "
              "of dissolved salts, at every U.S. Geological Survey site in 16 states with 20 or "
              "more years of daily data. Each record is tested with the seasonal Kendall method, "
              "implemented from its definition, and again on annual medians because consecutive "
              "months are not independent.",
         findings=["Of 91 freshwater sites, 30 are rising and 19 falling on the stricter test; "
                   "nearly half show no trend. There is no single national direction.",
                   "Georgia stands out: 16 of 25 sites are rising, in dilute streams mostly around "
                   "Atlanta.",
                   "The monthly test alone flags 72 of 91 sites as trending; the annual test "
                   "confirms 49."],
         alt="Map of conductance trends, direction of trend by state, and the steepest rising record",
         caption="Trends in specific conductance at 103 long-record stream sites, the direction "
                 "of trend by state, and the steepest freshwater rise."),
    dict(slug="dissolved-oxygen-forecast", name="Dissolved oxygen early warning",
         theme="monitoring", purpose="Machine-learning forecast of low oxygen, one to seven days ahead",
         stack="Python, scikit-learn (gradient boosting), conformal prediction",
         data="USGS daily sensor records, 103 sites",
         size=(2400, 675),
         text="A machine-learning model that forecasts the daily minimum dissolved oxygen in a "
              "stream one, three and seven days ahead from the readings a monitoring station "
              "already transmits, with a calibrated interval and the chance of falling below "
              "5&nbsp;mg/L. It is trained on 83 U.S. Geological Survey stations and tested on later "
              "years, both at those stations and at 20 stations it never saw.",
         findings=["Forecast error is 8 to 14% lower than persistence. At seven days the model only "
                   "ties the classical damped-anomaly forecast at stations with long histories.",
                   "Skill at stations the model never trained on matches skill at known ones, so "
                   "a newly installed sensor gets a working forecast, which the classical method "
                   "cannot give.",
                   "Three days ahead it catches about three quarters of new low-oxygen episodes, "
                   "at roughly four alarms per episode caught. Nominal 90% intervals cover 87 to "
                   "89% of outcomes."],
         alt="Forecast skill by horizon, share of new low-oxygen episodes caught, and an example forecast",
         caption="Forecast error removed relative to persistence, new low-oxygen episodes caught "
                 "at a 5% false-alarm rate, and three-day forecasts at one station in 2024."),
]

THEME_TEXT = {
    "monitoring": "Most water systems are operated without being continuously observed. I work on "
                  "the analytical layer of a monitoring network: where a limited number of sensors "
                  "should go, how to tell a failing instrument from a real change in the water, "
                  "which sensors to service first, and how to combine the records that different "
                  "agencies keep about the same water. I also study what long sensor records "
                  "say about how water quality is changing, and build machine-learning "
                  "forecasts that turn those records into early warnings.",
    "treatment": "Utilities facing new contaminant limits have to choose a treatment train under "
                 "real cost and regulatory constraints. I work on selection frameworks for advanced "
                 "filtration, with PFAS as the current focus, and on energy and nutrient recovery "
                 "in wastewater treatment.",
    "xai": "A prediction that directs inspection or investment has to be explained to the people "
           "it affects. I work on predictive models for infrastructure whose reasoning can be "
           "written out and audited, and on the materials and structural questions that determine "
           "how infrastructure ages. I also build the simulation and design tools that resilience "
           "planning depends on: what happens to a water network when a main or a source fails, "
           "and whether the design storm behind a drainage standard still holds.",
    "geospatial": "Satellite radar measures ground movement over whole regions. I use InSAR and GIS "
                  "to model subsidence and to assess combined environmental hazards for the "
                  "communities exposed to them.",
}


# ----------------------------------------------------------------------------- shared parts
def header(current: str) -> str:
    items = "\n".join(
        f'      <li><a href="{"./" if f == "index.html" else f}"'
        f'{" aria-current=\"page\"" if f == current else ""}>{label}</a></li>'
        for f, label, _ in PAGES)
    return f"""<header class="topbar">
  <div class="wrap">
    <a class="brand" href="./">
      <img src="{PHOTO}?v={PHOTO_VERSION}" alt="" width="600" height="600">
      <span>Taufiqur Rahaman</span>
    </a>
    <nav aria-label="Pages">
      <ul>
{items}
      </ul>
    </nav>
  </div>
</header>"""


def page(filename: str, title: str, body: str, description: str) -> str:
    home_page = filename == "index.html"
    full_title = "Taufiqur Rahaman · Lamar University" if home_page else f"{title} · Taufiqur Rahaman"
    url = SITE if home_page else SITE + filename
    heading = "" if home_page else f"<h1>{title}</h1>"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{escape(description)}">
<meta name="author" content="Taufiqur Rahaman">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/img/taufiqur-rahaman.jpg">
<link rel="canonical" href="{url}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='8' fill='%237a1f2b'/%3E%3Ctext x='32' y='43' font-family='Georgia,serif' font-size='30' fill='white' text-anchor='middle'%3ETR%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="assets/style.css?v={STYLE_VERSION}">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
{header(filename)}

<main id="content" class="wrap">
{heading}
{body}
</main>

<footer class="colophon">
  <div class="wrap">
    <p>Taufiqur Rahaman · Department of Industrial and Systems Engineering · Lamar University, Beaumont, Texas</p>
    <p><a href="{SCHOLAR}">Google Scholar</a> · <a href="{GITHUB}">GitHub</a> · <a href="{LINKEDIN}">LinkedIn</a> · Last updated {UPDATED}</p>
  </div>
</footer>
</body>
</html>
"""


def numbered(p: dict) -> str:
    """A reference with its bracketed number, as in a journal reference list."""
    return f'<span class="num">[{p["n"]}]</span><span>{citation(p)}</span>'


def citation(p: dict) -> str:
    doi = (f' <a href="https://doi.org/{p["doi"]}">https://doi.org/{p["doi"]}</a>'
           if p.get("doi") else "")
    return (f'{p["authors"]} ({p["year"]}). {p["title"]}. <em>{p["venue"]}</em>, '
            f'{p["detail"]}.{doi}')


def repo(slug: str) -> str:
    return f"{GITHUB}/{slug}"


# ----------------------------------------------------------------------------- pages
def home() -> str:
    themes = "\n".join(
        f'    <tr><th scope="row"><a href="research.html#{key}">{label}</a></th>'
        f'<td>{sum(p["theme"] == key for p in PUBLICATIONS)}</td>'
        f'<td>{", ".join(f"""<a href="software.html#{s["slug"]}">{s["name"]}</a>""" for s in SOFTWARE if s["theme"] == key) or "–"}</td></tr>'
        for key, label in THEMES.items())
    recent = "\n".join(f'    <li>{numbered(p)}</li>' for p in PUBLICATIONS[:3])
    return f"""
<div class="intro">
  <div>
    <h1>Taufiqur Rahaman</h1>
    <p class="role">Doctoral Researcher<br>
    Department of Industrial and Systems Engineering<br>
    Lamar University, Beaumont, Texas</p>
    <p class="links"><a href="{SCHOLAR}">Google Scholar</a> <a href="{GITHUB}">GitHub</a>
    <a href="{LINKEDIN}">LinkedIn</a></p>
  </div>
  <img src="{PHOTO}?v={PHOTO_VERSION}" alt="Portrait of Taufiqur Rahaman" width="600" height="600">
</div>

<p class="lead">I am a doctoral researcher in Industrial Engineering at Lamar University, supervised
by Dr. James Curry. My work concerns the data and analytics behind water and air infrastructure:
where to place sensors, how to combine what different agencies record, how to choose treatment, and
how to build predictive models that an engineer or a regulator can check by hand.</p>

<p>I trained as an environmental engineer. I hold an M.S. in Environmental Engineering from Lamar
University and a B.Sc. in Civil Engineering from Rajshahi University of Engineering and Technology,
and before graduate school I worked on industrial wastewater treatment design and on air and water
quality monitoring.</p>

<p>My research starts from a practical observation. Most water systems are operated without being
continuously observed, and the records that do exist sit in separate agencies that do not reference
one another. The treatment science is mature. What is missing is the layer that follows the sensor:
the data pipeline, the quality control, and analysis plain enough to act on. I work on that layer
and publish both the methods and the code.</p>

<section>
  <h2>Research at a glance</h2>
  <table class="grid">
    <thead><tr><th scope="col">Theme</th><th scope="col">Papers</th><th scope="col">Open-source software</th></tr></thead>
    <tbody>
{themes}
    </tbody>
  </table>
</section>

<section>
  <h2>Recent publications</h2>
  <ul class="refs">
{recent}
  </ul>
  <p class="more"><a href="publications.html">All publications</a></p>
</section>
"""


def research() -> str:
    blocks = []
    for key, label in THEMES.items():
        papers = "\n".join(
            f'      <li><a href="publications.html#p{p["n"]}">{p["short"]}</a>. {p["title"]}.</li>'
            for p in PUBLICATIONS if p["theme"] == key)
        tools = [s for s in SOFTWARE if s["theme"] == key]
        software = ("\n".join(
            f'      <li><a href="software.html#{s["slug"]}">{s["name"]}</a>. {s["purpose"]}.</li>'
            for s in tools) if tools else "      <li>None released yet.</li>")
        blocks.append(f"""
<section id="{key}">
  <h2>{label}</h2>
  <p>{THEME_TEXT[key]}</p>
  <dl class="linked">
    <dt>Papers</dt>
    <dd><ul>
{papers}
    </ul></dd>
    <dt>Software</dt>
    <dd><ul>
{software}
    </ul></dd>
  </dl>
</section>""")
    contents = " · ".join(f'<a href="#{k}">{v}</a>' for k, v in THEMES.items())
    return f"""
<p class="lead">My research falls into four themes. Each is listed here with the papers that
develop it and the software that implements it.</p>
<p class="contents">{contents}</p>
{"".join(blocks)}
"""


def publications() -> str:
    years = sorted({p["year"] for p in PUBLICATIONS}, reverse=True)
    blocks = []
    for year in years:
        items = "\n".join(
            f'    <li id="p{p["n"]}"><span class="num">[{p["n"]}]</span><span>{citation(p)} '
            f'<a class="tag" href="research.html#{p["theme"]}">{THEMES[p["theme"]]}</a></span></li>'
            for p in PUBLICATIONS if p["year"] == year)
        blocks.append(f"""
<section>
  <h2>{year}</h2>
  <ul class="refs">
{items}
  </ul>
</section>""")
    return f"""
<p class="lead">Eight peer-reviewed journal articles, most recent first. Each is tagged with its
research theme. Citation records are on <a href="{SCHOLAR}">Google Scholar</a>.</p>
{"".join(blocks)}
"""


def software() -> str:
    rows = "\n".join(
        f'    <tr><th scope="row"><a href="#{s["slug"]}">{s["name"]}</a></th>'
        f'<td>{s["purpose"]}</td><td>{s["data"]}</td></tr>' for s in SOFTWARE)
    entries = []
    for i, s in enumerate(SOFTWARE, start=1):
        findings = "\n".join(f"    <li>{f}</li>" for f in s["findings"])
        narrow = ' class="narrow"' if s.get("narrow") else ""
        w, h = s["size"]
        entries.append(f"""
<section id="{s["slug"]}" class="entry">
  <h2>{s["name"]}</h2>
  <p>{s["text"]}</p>
  <ul class="findings">
{findings}
  </ul>
  <figure>
    <img src="assets/img/{s["slug"]}.png" alt="{escape(s["alt"])}" loading="lazy" width="{w}" height="{h}"{narrow}>
    <figcaption><span>Figure {i}.</span> {s["caption"]}</figcaption>
  </figure>
  <dl class="facts">
    <dt>Theme</dt><dd><a href="research.html#{s["theme"]}">{THEMES[s["theme"]]}</a></dd>
    <dt>Built with</dt><dd>{s["stack"]}</dd>
    <dt>Data</dt><dd>{s["data"]}</dd>
    <dt>Repository</dt><dd><a href="{repo(s["slug"])}">github.com/rahamantaufiqur27/{s["slug"]}</a></dd>
  </dl>
</section>""")
    return f"""
<p class="lead">Open-source implementations of the methods in my papers. Each runs on public U.S.
data, is distributed with tests, and documents its limitations. The results quoted are reproduced
by the scripts in each repository.</p>

<table class="grid">
  <thead><tr><th scope="col">Project</th><th scope="col">Purpose</th><th scope="col">Data</th></tr></thead>
  <tbody>
{rows}
  </tbody>
</table>
{"".join(entries)}
"""


def cv() -> str:
    return f"""
<section>
  <h2>Education</h2>
  <table class="cv">
    <tr><th scope="row">2025–present</th>
        <td><strong>Ph.D., Industrial Engineering</strong> (in progress)<br>
        Lamar University, Beaumont, Texas. Advisor: Dr. James Curry.</td></tr>
    <tr><th scope="row">2023–2024</th>
        <td><strong>M.S., Environmental Engineering</strong><br>
        Lamar University, Beaumont, Texas.</td></tr>
    <tr><th scope="row"></th>
        <td><strong>B.Sc., Civil Engineering</strong><br>
        Rajshahi University of Engineering and Technology, Bangladesh.</td></tr>
  </table>
</section>

<section>
  <h2>Academic appointments</h2>
  <table class="cv">
    <tr><th scope="row">2025–present</th>
        <td><strong>Doctoral Researcher</strong><br>
        Department of Industrial and Systems Engineering, Lamar University.</td></tr>
    <tr><th scope="row">2026–present</th>
        <td><strong>Graduate Research Assistant</strong><br>
        Department of Civil and Environmental Engineering, Lamar University.</td></tr>
  </table>
</section>

<section>
  <h2>Publications and software</h2>
  <p>Eight peer-reviewed journal articles, listed on the <a href="publications.html">publications
  page</a>, and eleven open-source research tools, described on the <a href="software.html">software
  page</a>.</p>
</section>

<section>
  <h2>Peer review</h2>
  <ul class="plain">
    <li><em>American Journal of Data Science and Analytics</em></li>
    <li><em>Journal of Sustainable Development and Policy</em></li>
    <li><em>International Journal of Scientific Interdisciplinary Research</em></li>
    <li><em>American Journal of Interdisciplinary Studies</em></li>
    <li><em>American Journal of Advanced Technology and Engineering Solutions</em></li>
  </ul>
</section>

<section>
  <h2>Awards</h2>
  <table class="cv">
    <tr><th scope="row">2025</th>
        <td>Best Online Paper Presentation Award, American Scholarly Research Conference.</td></tr>
    <tr><th scope="row"></th>
        <td>Departmental Scholarship, Department of Civil and Environmental Engineering, Lamar
        University.</td></tr>
  </table>
</section>

<section>
  <h2>Invited talks</h2>
  <table class="cv">
    <tr><th scope="row">March 2027</th>
        <td>Keynote, Global Summit on Environmental Engineering and Sustainable Chemistry, Zurich.</td></tr>
  </table>
</section>

<section>
  <h2>Professional memberships</h2>
  <ul class="plain">
    <li>Institute of Electrical and Electronics Engineers (IEEE)</li>
    <li>Institute for Operations Research and the Management Sciences (INFORMS)</li>
    <li>Institute of Industrial and Systems Engineers (IISE)</li>
    <li>Society of Manufacturing Engineers (SME)</li>
    <li>American Society for Quality (ASQ)</li>
  </ul>
</section>
"""


BODIES = {
    "index.html": (home, "Taufiqur Rahaman is a doctoral researcher in Industrial Engineering at "
                         "Lamar University working on sensor networks, data integration and "
                         "auditable models for water and air infrastructure."),
    "research.html": (research, "Research themes of Taufiqur Rahaman, each with its papers and "
                                "open-source software."),
    "publications.html": (publications, "Peer-reviewed publications of Taufiqur Rahaman, by year."),
    "software.html": (software, "Open-source research software by Taufiqur Rahaman for water and "
                                "environmental systems."),
    "cv.html": (cv, "Curriculum vitae of Taufiqur Rahaman: education, appointments, service and "
                    "recognition."),
}

if __name__ == "__main__":
    for filename, _, title in PAGES:
        make, description = BODIES[filename]
        (ROOT / filename).write_text(page(filename, title, make(), description), encoding="utf-8",
                                     newline="\n")
        print("wrote", filename)
