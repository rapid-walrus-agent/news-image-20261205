"""Verified editorial content for 'THE WORLD IN ONE DAY', Saturday 5 December 2026."""

MASTHEAD = {
    "kicker": "INDEPENDENT WORLD DISPATCH · VERIFIED EDITION",
    "title": "THE WORLD IN ONE DAY",
    "date": "SATURDAY 5 DECEMBER 2026",
    "sub": "25 STORIES SOURCED & VERIFIED TO 5 DEC 2026",
}

NUMBERS_STRIP = [
    "26 dead in Fujian tunnel fire",
    "30 hostages at Reko Diq mine",
    "12,500 Ebola cases",
    "6,943 US measles cases",
    "Nasdaq -2.37%",
]

CERTAINTY_META = {
    "OFFICIAL": {
        "label": "OFFICIAL",
        "desc": "An authority's own word",
        "bg": (24, 78, 128),
        "fg": (255, 255, 255),
    },
    "CONFIRMED": {
        "label": "CONFIRMED",
        "desc": "Two or more outlets",
        "bg": (28, 114, 74),
        "fg": (255, 255, 255),
    },
    "REPORTED": {
        "label": "REPORTED",
        "desc": "One outlet",
        "bg": (176, 108, 22),
        "fg": (255, 255, 255),
    },
    "CLAIM": {
        "label": "CLAIM",
        "desc": "One side, unverified",
        "bg": (156, 44, 52),
        "fg": (255, 255, 255),
    },
}

PANELS = [
    {
        "id": "tunnel",
        "tag": "CHINA · DISASTER",
        "headline": "Tunnel fire kills 26 in Fujian",
        "body": "A semi-trailer caught fire in a highway tunnel in Fujian on Friday evening; 26 dead.",
        "source": "Horizon / Xinhua",
        "certainty": "CONFIRMED",
    },
    {
        "id": "hormuz",
        "tag": "HORMUZ · SECURITY",
        "headline": "US destroys second Iranian sea drone",
        "body": "US forces destroyed another Iranian uncrewed vessel suspected of laying mines in the Strait of Hormuz, the second in a week.",
        "source": "CENTCOM via Xinhua",
        "certainty": "OFFICIAL",
    },
    {
        "id": "kyiv",
        "tag": "UKRAINE · WAR",
        "headline": "Evening strike on Kyiv kills two",
        "body": "A Russian attack on Friday evening killed two people in Kyiv and wounded at least eleven.",
        "source": "Kyiv authorities via Horizon",
        "certainty": "REPORTED",
    },
    {
        "id": "rekodiq",
        "tag": "PAKISTAN · HOSTAGES",
        "headline": "Separatists seize 30 at Reko Diq mine",
        "body": "Fighters attacked the Barrick-operated Reko Diq mining site in Balochistan and took 30 people hostage.",
        "source": "Horizon",
        "certainty": "REPORTED",
    },
    {
        "id": "markets",
        "tag": "MARKETS",
        "headline": "AI sell-off deepens: Nasdaq -2.37%",
        "body": "S&P 500 -1.47% to 7,297; Nikkei -2.70%; Brent $91.63.",
        "source": "Market close data via Horizon",
        "certainty": "CONFIRMED",
    },
    {
        "id": "ebola",
        "tag": "AFRICA · HEALTH",
        "headline": "Ebola cases top 12,500",
        "body": "Multi-country outbreak passed 12,500 confirmed cases and 6,166 deaths; Nigeria & Kenya containing, DR Congo still transmitting.",
        "source": "Africa CDC via Xinhua",
        "certainty": "OFFICIAL",
    },
    {
        "id": "waltz",
        "tag": "UNITED STATES · POLITICS",
        "headline": "Waltz named White House press secretary",
        "body": "Trump named UN ambassador Mike Waltz to take the post on 1 January.",
        "source": "Trump announcement via AJP / TOI",
        "certainty": "OFFICIAL",
    },
    {
        "id": "lagarde",
        "tag": "EUROPE · ECONOMY",
        "headline": "Lagarde to chair World Economic Forum",
        "body": "The WEF board voted unanimously to offer ECB president Christine Lagarde the chair.",
        "source": "WEF via Xinhua",
        "certainty": "OFFICIAL",
    },
    {
        "id": "siegel",
        "tag": "CULTURE",
        "headline": "Eurovision legend Ralph Siegel dies at 81",
        "body": "The German producer behind 'Ein bisschen Frieden', with 2,000+ songs and 24 Eurovision entries, died in Munich.",
        "source": "German media reports",
        "certainty": "REPORTED",
    },
]

ALSO_ON_SATURDAY = [
    {
        "region": "EUROPE",
        "headline": "Britain and France deny 'leaders' call' ever happened; Moscow summons both ambassadors",
        "source": "Xinhua",
        "certainty": "OFFICIAL",
    },
    {
        "region": "UKRAINE TALKS",
        "headline": "US, EU, NATO and Kyiv ask Moscow to name a date for talks",
        "source": "joint statement",
        "certainty": "OFFICIAL",
    },
    {
        "region": "ESPIONAGE",
        "headline": "Ukraine and Poland expose a Russian-run sabotage network",
        "source": "Ukraine security service",
        "certainty": "OFFICIAL",
    },
    {
        "region": "EUROPE",
        "headline": "France and Baltic states sign accord against Russian hybrid operations",
        "source": "Times of India",
        "certainty": "CONFIRMED",
    },
    {
        "region": "RUSSIA",
        "headline": "Sarov nuclear centre: five deaths confirmed after Thursday's blast; no radiation leak",
        "source": "Russian authorities",
        "certainty": "OFFICIAL",
    },
    {
        "region": "INDONESIA",
        "headline": "Papua unrest toll confirmed at 62, police say",
        "source": "Xinhua",
        "certainty": "REPORTED",
    },
    {
        "region": "UNITED STATES",
        "headline": "John Bolton sentenced to six months over classified notes",
        "source": "court reports",
        "certainty": "CONFIRMED",
    },
    {
        "region": "UNITED STATES",
        "headline": "Supreme Court refuses to halt Fort Hood shooter's execution, set for Saturday",
        "source": "AP via Times of India",
        "certainty": "CONFIRMED",
    },
    {
        "region": "UNITED STATES",
        "headline": "Four deputies shot in Texas standoff; suspect killed",
        "source": "Times of India",
        "certainty": "REPORTED",
    },
    {
        "region": "HEALTH",
        "headline": "US measles cases reach 6,943 in 2026, triple 2025",
        "source": "CDC",
        "certainty": "OFFICIAL",
    },
    {
        "region": "ECONOMY",
        "headline": "OECD: world growth to reach 3.2% in 2026",
        "source": "OECD via Xinhua",
        "certainty": "OFFICIAL",
    },
    {
        "region": "CUBA",
        "headline": "Plane drops leaflets over Havana calling for elections",
        "source": "Horizon",
        "certainty": "REPORTED",
    },
    {
        "region": "GAZA",
        "headline": "Hospital strike kills six, medics say",
        "source": "single-source reports",
        "certainty": "CLAIM",
    },
    {
        "region": "AVIATION",
        "headline": "Rare FAA ground stop during copper-to-fiber upgrade",
        "source": "reports",
        "certainty": "REPORTED",
    },
    {
        "region": "TECH",
        "headline": "YouTube to cut AI-music revenue in favour of human artists",
        "source": "reports",
        "certainty": "REPORTED",
    },
    {
        "region": "JAPAN",
        "headline": "Yen slips to 161.17 after US-Japan finance chiefs meet",
        "source": "Horizon",
        "certainty": "CONFIRMED",
    },
]

LEFT_OUT = [
    "US F-16 down near Hormuz — 4 Dec (pilot rescued that day)",
    "Kyiv mourns 13 / mall strike — 3-4 Dec",
    "Sydney's 41.7°C heat record — 4 Dec",
    "Fort Hood execution itself — carried out 6 Dec",
]
