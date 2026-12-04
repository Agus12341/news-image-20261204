"""The day's news: Friday 4 December 2026.

Every story below happened, or was first reported, on 4 December 2026.
Each carries its region, its source and its status, as the front page shows.
Status: CONFIRMED = reported by multiple outlets or an official source;
REPORTED = reported by a named outlet; CLAIM = an unverified claim, shown as one.
"""

DATE = "FRIDAY 4 DECEMBER 2026"
DATE_SHORT = "4 DEC"

LEAD = {
    "region": "UKRAINE",
    "area": "EUROPE",
    "headline": "KYIV MOURNS 13 KILLED IN RUSSIAN STRIKES",
    "deck": "FLAGS AT HALF-MAST AFTER TWO DAYS OF STRIKES HIT HOMES AND AN OBOLON MALL.",
    "source": "UA.NEWS",
    "status": "CONFIRMED",
}

# 39 grid stories, interleaved across regions so each column mixes the world.
GRID = [
    {"region": "RUSSIA", "area": "EUROPE", "headline": "US ENVOYS TO MOSCOW AFTER ABU DHABI TALKS", "source": "NEXUS EUROPA", "status": "REPORTED"},
    {"region": "IRAN", "area": "MIDDLE EAST", "headline": "IRAN CLAIMS MORE TANKERS HIT MINES IN HORMUZ", "source": "REUTERS", "status": "CLAIM"},
    {"region": "USA", "area": "AMERICAS", "headline": "TRUMP SIGNS LAW TO SPEED ENERGY, GRID BUILDS", "source": "APPRISED", "status": "CONFIRMED"},
    {"region": "NORTH KOREA", "area": "ASIA", "headline": "KIM RETURNS HOME BY TRAIN AFTER CHINA VISIT", "source": "KCNA", "status": "CONFIRMED"},
    {"region": "GERMANY", "area": "EUROPE", "headline": "BERLIN SUMMONS RUSSIAN ENVOY, SENDS MORE MISSILES", "source": "EURONEWS", "status": "CONFIRMED"},
    {"region": "IRAN", "area": "MIDDLE EAST", "headline": "IRAN ASKS UN TO PRESS US TO LIFT BLOCKADE", "source": "BBC", "status": "CONFIRMED"},
    {"region": "USA", "area": "AMERICAS", "headline": "NVIDIA CHIEF GRILLED BY SENATE OVER CHINA CHIPS", "source": "THE HILL", "status": "CONFIRMED"},
    {"region": "INDIA", "area": "ASIA", "headline": "INDIA SURPRISES WITH HALF-POINT RATE HIKE", "source": "REUTERS", "status": "CONFIRMED"},
    {"region": "RUSSIA", "area": "EUROPE", "headline": "LAVROV: LEAKED MACRON-BURNHAM CALL IS AUTHENTIC", "source": "STOCKBIZ", "status": "CLAIM"},
    {"region": "USA", "area": "MIDDLE EAST", "headline": "SENATE GOP OPEN TO LIMITING IRAN WAR", "source": "BBC", "status": "REPORTED"},
    {"region": "USA", "area": "AMERICAS", "headline": "TECH GIANTS WARN AI THREATENS CYBERSECURITY", "source": "STOCKBIZ", "status": "CONFIRMED"},
    {"region": "PHILIPPINES", "area": "ASIA", "headline": "SARA DUTERTE TAKES STAND AT HER OWN TRIAL", "source": "PHILSTAR", "status": "CONFIRMED"},
    {"region": "EU", "area": "EUROPE", "headline": "EU CUTS RELOCATION PLEDGES TO 30,000 FOR 2027", "source": "EURONEWS", "status": "CONFIRMED"},
    {"region": "BAHRAIN", "area": "MIDDLE EAST", "headline": "IRAN DRONES DESTROYED US PATRIOT RADAR IN BAHRAIN", "source": "NYT", "status": "REPORTED"},
    {"region": "USA", "area": "AMERICAS", "headline": "US JOBS REPORT DUE: 86,000-92,000 EXPECTED", "source": "NEWSBYAGENTS", "status": "REPORTED"},
    {"region": "CHINA", "area": "ASIA", "headline": "CHINA PATROLS EAST CHINA SEA AMID JAPAN ROW", "source": "10THINGS", "status": "CONFIRMED"},
    {"region": "SERBIA", "area": "EUROPE", "headline": "SERBIA RULING PARTY TO BOYCOTT 27 DEC VOTE", "source": "EURONEWS", "status": "CONFIRMED"},
    {"region": "SAUDI ARABIA", "area": "MIDDLE EAST", "headline": "SAUDIS DOWN HOUTHI MISSILE OVER RIYADH AGAIN", "source": "ANADOLU", "status": "CONFIRMED"},
    {"region": "USA", "area": "AMERICAS", "headline": "EX-NSA CHIEF BOLTON DUE TO BE SENTENCED TODAY", "source": "NEWSBYAGENTS", "status": "CONFIRMED"},
    {"region": "CHINA", "area": "ASIA", "headline": "PENTAGON: CHINA TESTED SPACE WEAPON IN OCTOBER", "source": "10THINGS", "status": "REPORTED"},
    {"region": "ITALY", "area": "EUROPE", "headline": "ITALY HALTS IN 24-HOUR GENERAL STRIKE", "source": "IL SOLE 24 ORE", "status": "CONFIRMED"},
    {"region": "ISRAEL", "area": "MIDDLE EAST", "headline": "NETANYAHU WEIGHED IRAN STRIKE, THEN BACKED OFF", "source": "ONEST", "status": "REPORTED"},
    {"region": "VENEZUELA", "area": "AMERICAS", "headline": "EXILED GONZALEZ RETURNS TO VENEZUELA", "source": "BBC", "status": "CONFIRMED"},
    {"region": "SOUTH KOREA", "area": "ASIA", "headline": "KOSPI TOUCHES BULL MARKET, THEN SLIPS", "source": "CNBC", "status": "CONFIRMED"},
    {"region": "ESTONIA", "area": "EUROPE", "headline": "ESTONIA SHUTS RUSSIA BORDER OVER SABOTAGE PLOTS", "source": "UBUNTUSAFA", "status": "CONFIRMED"},
    {"region": "ISRAEL", "area": "MIDDLE EAST", "headline": "SIX MPS QUIT BENNETT PARTY IN ISRAEL SHAKE-UP", "source": "UBUNTUSAFA", "status": "CONFIRMED"},
    {"region": "URUGUAY", "area": "AMERICAS", "headline": "MERCOSUR SUMMIT OPENS AS MILEI TAKES CHAIR", "source": "MERCOPRESS", "status": "CONFIRMED"},
    {"region": "JAPAN", "area": "ASIA", "headline": "NIKKEI TOPS 62,000, THEN TURNS LOWER", "source": "NEWSBYAGENTS", "status": "CONFIRMED"},
    {"region": "FRANCE", "area": "EUROPE", "headline": "EU, FRANCE WIDEN CHECKS ON 670 SHADOW SHIPS", "source": "NEWSBYAGENTS", "status": "CONFIRMED"},
    {"region": "NETHERLANDS", "area": "EUROPE", "headline": "DUTERTE TRIAL REACHES DAY 5 AT THE HAGUE", "source": "UBUNTUSAFA", "status": "CONFIRMED"},
    {"region": "USA", "area": "AMERICAS", "headline": "DEMOCRATS FLIP MINNESOTA SEAT BY 317 VOTES", "source": "CBS", "status": "CONFIRMED"},
    {"region": "ASIA", "area": "ASIA", "headline": "JAPAN, CHINA, S. KOREA HEALTH CHIEFS MEET", "source": "NEWSBYAGENTS", "status": "CONFIRMED"},
    {"region": "EUROPE", "area": "EUROPE", "headline": "EUROPE FACES 16% RISE IN COVERT SABOTAGE", "source": "NEXUS EUROPA", "status": "REPORTED"},
    {"region": "SUDAN", "area": "AFRICA", "headline": "UN CONDEMNS DARFUR DRONE STRIKE ON AID HOUSE", "source": "NEWSBYAGENTS", "status": "CONFIRMED"},
    {"region": "USA", "area": "AMERICAS", "headline": "SENATE DEMOCRATS MOVE TO BLOCK SAUDI NUCLEAR DEAL", "source": "JERUSALEM POST", "status": "REPORTED"},
    {"region": "JAPAN", "area": "ASIA", "headline": "SOFTBANK SHARES JUMP ABOUT 10% IN TOKYO", "source": "NEWSBYAGENTS", "status": "CONFIRMED"},
    {"region": "EUROPE", "area": "EUROPE", "headline": "GAIA DELIVERS MOST DETAILED MILKY WAY MAP YET", "source": "BBC", "status": "CONFIRMED"},
    {"region": "UGANDA", "area": "AFRICA", "headline": "KAMPALA BIDS FAREWELL TO CHAMELEONE", "source": "TUKO", "status": "CONFIRMED"},
    {"region": "MOZAMBIQUE", "area": "AFRICA", "headline": "COSAFA U-17 CHAMPIONSHIPS OPEN IN MAPUTO", "source": "NEWSBYAGENTS", "status": "CONFIRMED"},
]

# 6 one-line ticker items, each a dated story of the same day.
TICKER = [
    {"region": "AUSTRALIA", "headline": "SYDNEY BRACES FOR FIRST BIG HEATWAVE, 40C", "short": "SYDNEY HEATWAVE 40C", "source": "7NEWS"},
    {"region": "AUSTRALIA", "headline": "COURT: WOOLWORTHS DISCOUNTS WERE MISLEADING", "short": "WOOLWORTHS RULED MISLEADING", "source": "ACCC"},
    {"region": "MARKETS", "headline": "BRENT CRUDE FALLS $2.39 TO $92.94 A BARREL", "short": "BRENT $92.94", "source": "STOCKBIZ"},
    {"region": "MARKETS", "headline": "BITCOIN STEADIES NEAR $93,000 AFTER ROUT", "short": "BITCOIN $93K", "source": "NEWSBYAGENTS"},
    {"region": "SWITZERLAND", "headline": "SINDAROV LEADS WORLD TITLE MATCH 5-3", "short": "SINDAROV LEADS 5-3", "source": "NEWSBYAGENTS"},
    {"region": "ENGLAND", "headline": "NEWCASTLE BEAT MAN UTD 2-1, BARNES BRACE", "short": "NEWCASTLE 2-1 MAN UTD", "source": "UBUNTUSAFA"},
]

# Timed markers for the UTC strip (times the sources state), in time order.
UTC_EVENTS = [
    ("00:00", "SEOUL OPENS HIGHER"),
    ("04:30", "RBI RATE HIKE"),
    ("06:00", "KYIV DAY OF MOURNING"),
    ("13:30", "US JOBS REPORT"),
]

ALL_STORIES = [LEAD] + GRID + TICKER
