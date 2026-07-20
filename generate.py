#!/usr/bin/env python3
"""
Generates the static "Legends Archive" site.
Data-driven: edit DATA below (or move it to data.json) and re-run to add new entries.
"""
import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, "site")
PLAYERS_DIR = os.path.join(SITE, "players")

SECTIONS = [
    {
        "id": "golden-era",
        "title": "Golden Era",
        "range": "1950s – 1970s",
    },
    {
        "id": "modern-greats",
        "title": "Modern Greats",
        "range": "1980s – 2000s",
    },
    {
        "id": "contemporary-icons",
        "title": "Contemporary Icons",
        "range": "2000s – Present",
    },
    {
        "id": "sporting-icons",
        "title": "Sporting Icons",
        "range": "Beyond the Pitch",
    },
]

DATA = [
    # -------- Golden Era --------
    dict(section="golden-era", name="Pelé", org="Santos / Brazil", years="1956–1977",
         title="The Man Who Made Football Beautiful",
         bio=("Edéson Arantes do Nascimento signed for Santos as a teenager and, within two years, was lifting "
              "the World Cup as a 17-year-old. Over the next two decades he became the sport's first true global "
              "icon, credited with turning football into worldwide entertainment as much as competition."),
         facts=["Won the World Cup three times (1958, 1962, 1970) — still the only player to do so",
                "Scored more than 1,000 senior career goals for club and country",
                "Named FIFA Player of the Century (jointly) in 2000"]),
    dict(section="golden-era", name="Alfredo Di Stéfano", org="Real Madrid / Spain", years="1953–1966",
         title="The Blond Arrow",
         bio=("Born in Argentina and capped by three different national teams, Di Stéfano was the organizing "
              "force behind Real Madrid's early European dominance — a forward who dropped deep to build play "
              "and still arrived to finish it."),
         facts=["Scored in each of the first five European Cup finals (1956–60), all won by Real Madrid",
                "Won two Ballon d'Or awards, in 1957 and 1959",
                "Top scorer in La Liga a joint-record five times"]),
    dict(section="golden-era", name="Franz Beckenbauer", org="Bayern Munich / West Germany", years="1964–1977",
         title="Der Kaiser",
         bio=("Beckenbauer redefined what a defender could be, pushing forward from the back line with a composure "
              "no one had seen from that position before. He remains one of only two men to win the World Cup as "
              "both captain and manager."),
         facts=["Captained West Germany to the 1974 World Cup title, then managed them to the 1990 title",
                "Won the Ballon d'Or in 1972 and 1976",
                "Pioneered the modern attacking sweeper (‘libero’) role"]),
    dict(section="golden-era", name="Johan Cruyff", org="Ajax / Barcelona / Netherlands", years="1964–1984",
         title="Architect of Total Football",
         bio=("Cruyff was the on-field embodiment of Total Football — the idea that any player could occupy any "
              "position. He carried that philosophy from Ajax to Barcelona, first as a player and later as a coach "
              "who built the club's modern identity."),
         facts=["Won the Ballon d'Or three times (1971, 1973, 1974)",
                "Led the Netherlands to the 1974 World Cup final with a revolutionary style of play",
                "The ‘Cruyff Turn’ remains one of football's most imitated moves"]),
    dict(section="golden-era", name="Eusébio", org="Benfica / Portugal", years="1961–1975",
         title="The Black Panther",
         bio=("Born in Mozambique, Eusébio arrived at Benfica and became one of the most feared finishers in "
              "Europe, powering the club to its 1962 European Cup and Portugal to a historic World Cup semi-final."),
         facts=["Won the 1965 Ballon d'Or",
                "Top scorer at the 1966 World Cup with nine goals",
                "Scored 638 goals in 614 games for Benfica"]),
    dict(section="golden-era", name="Bobby Charlton", org="Manchester United / England", years="1956–1973",
         title="The Gentleman of English Football",
         bio=("A survivor of the 1958 Munich air disaster, Charlton rebuilt his career into one of English "
              "football's greatest, anchoring Manchester United's midfield for over a decade and England's only "
              "World Cup-winning side."),
         facts=["World Cup winner with England in 1966",
                "European Cup winner with Manchester United in 1968",
                "Held Manchester United's all-time scoring record for 43 years"]),

    # -------- Modern Greats --------
    dict(section="modern-greats", name="Diego Maradona", org="Napoli / Argentina", years="1976–1997",
         title="El Diego",
         bio=("No player before or since has carried a team the way Maradona carried Argentina to the 1986 World "
              "Cup, or an unfashionable Napoli to its only two Serie A titles. His genius and his flaws were both "
              "outsized — which is part of why he is still argued about more than anyone else in the sport."),
         facts=["Scored the 'Goal of the Century' against England at the 1986 World Cup",
                "Captained Argentina to the 1986 World Cup title",
                "Won two Serie A titles with Napoli (1987, 1990)"]),
    dict(section="modern-greats", name="Zinedine Zidane", org="Juventus / Real Madrid / France", years="1988–2006",
         title="Zizou",
         bio=("Zidane combined physical power with a footballer's touch rarely seen in a player his size, "
              "producing moments — a World Cup final header, a Champions League final volley — that became "
              "instant highlights of the sport's history."),
         facts=["World Cup winner with France in 1998; named tournament's best player in 2006",
                "Scored a volleyed winner in the 2002 Champions League final",
                "Won the Ballon d'Or in 1998"]),
    dict(section="modern-greats", name="Ronaldo Nazário", org="Barcelona / Inter / Real Madrid / Brazil", years="1993–2011",
         title="O Fenômeno",
         bio=("Before injuries slowed him, Ronaldo was arguably the most devastating striker the game had produced "
              "— pace, balance, and finishing combined in a way opponents simply couldn't defend against."),
         facts=["Youngest ever winner of the Ballon d'Or, at age 20 in 1997",
                "Top scorer at the 2002 World Cup, which Brazil won",
                "Won FIFA World Player of the Year three times"]),
    dict(section="modern-greats", name="Ronaldinho", org="Barcelona / AC Milan / Brazil", years="1998–2015",
         title="The Magician",
         bio=("Ronaldinho played football as if it were improvisation — no-look passes, elastico dribbles, "
              "impossible chips — while still winning at the highest level, anchoring a Barcelona side built "
              "around his creativity."),
         facts=["World Cup winner with Brazil in 2002",
                "FIFA World Player of the Year in 2004 and 2005",
                "Won the Champions League and two La Liga titles with Barcelona"]),
    dict(section="modern-greats", name="Roberto Baggio", org="Juventus / AC Milan / Italy", years="1982–2004",
         title="Il Divin Codino",
         bio=("Known for his ponytail as much as his left foot, Baggio was Italian football's most elegant "
              "playmaker across two decades, prized for his free kicks and his composure under pressure."),
         facts=["Won the Ballon d'Or in 1993",
                "Scored in four different World Cup tournaments for Italy",
                "Won Serie A titles with three different clubs"]),
    dict(section="modern-greats", name="Paolo Maldini", org="AC Milan / Italy", years="1984–2009",
         title="Il Capitano",
         bio=("Maldini spent his entire 25-year career at a single club, redefining what it meant to defend at "
              "the highest level with positioning so precise he rarely needed to make a visible tackle."),
         facts=["Won the Champions League/European Cup five times with AC Milan",
                "Made a club-record 902 appearances for AC Milan",
                "Named UEFA Club Defender of the Year multiple times"]),

    # -------- Contemporary Icons --------
    dict(section="contemporary-icons", name="Lionel Messi", org="Barcelona / PSG / Inter Miami / Argentina", years="2004–Present",
         title="La Pulga",
         bio=("Messi has spent two decades rewriting what's statistically possible for a footballer, pairing "
              "individual brilliance with a World Cup title that silenced the last doubters of his legacy."),
         facts=["Holds the record for most Ballon d'Or awards, with eight",
                "Captained Argentina to the 2022 World Cup title",
                "All-time leading scorer in Champions League and Copa América history"]),
    dict(section="contemporary-icons", name="Cristiano Ronaldo", org="Man United / Real Madrid / Al Nassr / Portugal", years="2002–Present",
         title="CR7",
         bio=("Ronaldo turned athletic discipline into a two-decade weapon, adapting his game from winger to "
              "out-and-out striker while remaining prolific well into his forties, closing in on 1,000 career "
              "goals — a milestone no player has ever reached."),
         facts=["Football's all-time leading goal-scorer for club and country",
                "Won the Ballon d'Or five times",
                "Won the UEFA Champions League a record five times"]),
    dict(section="contemporary-icons", name="Xavi Hernández", org="Barcelona / Spain", years="1998–2015",
         title="The Metronome",
         bio=("Xavi rarely made a highlight reel, and that was the point — he was the passing rhythm that "
              "Barcelona and Spain's tiki-taka era were built around, dictating games without ever seeming to "
              "hurry."),
         facts=["World Cup winner with Spain in 2010; European champion in 2008 and 2012",
                "Won the Champions League four times with Barcelona",
                "Made more competitive appearances for Barcelona than any player before him"]),
    dict(section="contemporary-icons", name="Andrés Iniesta", org="Barcelona / Spain", years="1999–2018",
         title="Don Andrés",
         bio=("Iniesta's low-key style masked a decade of decisive moments, none bigger than the extra-time goal "
              "that won Spain its first World Cup in 2010."),
         facts=["Scored the winning goal in the 2010 World Cup final",
                "Won the Champions League four times with Barcelona",
                "Named UEFA Best Player in Europe in 2012"]),
    dict(section="contemporary-icons", name="Thierry Henry", org="Arsenal / Barcelona / France", years="1994–2014",
         title="Titi",
         bio=("Henry's blend of speed and finishing made him the face of Arsenal's 'Invincibles' — the only "
              "team to go a full Premier League season unbeaten — and the club's all-time leading scorer."),
         facts=["Arsenal's all-time record goal-scorer",
                "World Cup winner with France in 1998",
                "Named PFA Players' Player of the Year twice"]),
    dict(section="contemporary-icons", name="Iker Casillas", org="Real Madrid / Spain", years="1999–2020",
         title="San Iker",
         bio=("Casillas became Real Madrid's youngest ever Champions League winner as a goalkeeper at 19, then "
              "spent two decades as one of the position's most reliable performers for both club and country."),
         facts=["Captained Spain to the 2010 World Cup and two European Championships (2008, 2012)",
                "Won the UEFA Champions League three times with Real Madrid",
                "Holds the record for most clean sheets in Champions League history"]),

    # -------- Sporting Icons --------
    dict(section="sporting-icons", name="Muhammad Ali", org="Boxing", years="1960–1981",
         title="The Greatest",
         bio=("Ali fought as brilliantly outside the ring as inside it, using his platform to take unpopular "
              "public stands that reshaped how athletes were expected to engage with the world."),
         facts=["Three-time world heavyweight champion",
                "Olympic gold medalist at the 1960 Rome Games",
                "Named Sportsman of the Century by Sports Illustrated"]),
    dict(section="sporting-icons", name="Michael Jordan", org="Chicago Bulls / Basketball", years="1984–2003",
         title="His Airness",
         bio=("Jordan's six championships with the Chicago Bulls, paired with a competitiveness that became its "
              "own legend, turned him into the sport's defining figure and a global marketing phenomenon."),
         facts=["Won six NBA championships, all with the Chicago Bulls",
                "Five-time NBA Most Valuable Player",
                "Two-time Olympic gold medalist"]),
    dict(section="sporting-icons", name="Serena Williams", org="Tennis", years="1995–2022",
         title="Dominance, Redefined",
         bio=("Across three decades, Williams combined power tennis with relentless mental toughness to become "
              "the most successful player of the Open Era, while opening doors for a generation that followed."),
         facts=["Won 23 Grand Slam singles titles — the most of the Open Era",
                "Held the world No. 1 ranking for a total of 319 weeks",
                "Won four Olympic gold medals"]),
    dict(section="sporting-icons", name="Usain Bolt", org="Track & Field", years="2002–2017",
         title="Lightning Bolt",
         bio=("Bolt's world records in the 100m and 200m weren't just wins — they were a step-change in what "
              "sprinting was believed to look like, delivered with a showman's flair the sport had rarely seen."),
         facts=["Eight-time Olympic gold medalist",
                "Set world records in the 100m (9.58s) and 200m (19.19s)",
                "Only sprinter to win Olympic 100m and 200m gold at three consecutive Games"]),
    dict(section="sporting-icons", name="Michael Phelps", org="Swimming", years="2000–2016",
         title="The Flying Fish",
         bio=("Phelps's medal count across five Olympic Games is unmatched by any athlete in any sport, built on "
              "a rare combination of physiology, technique, and an obsessive training regimen."),
         facts=["Most decorated Olympian in history, with 28 medals",
                "Won a record eight gold medals at a single Games (Beijing, 2008)",
                "Set 39 individual world records over his career"]),
]

# ---- assign sequence numbers and slugs ----
def slugify(name):
    s = name.lower()
    s = (s.replace("é", "e").replace("è", "e").replace("á", "a")
           .replace("ó", "o").replace("ú", "u").replace("ü", "u")
           .replace("ö", "o").replace("à", "a").replace("â", "a")
           .replace("ã", "a"))
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s

for i, entry in enumerate(DATA, start=1):
    entry["num"] = f"{i:03d}"
    entry["slug"] = slugify(entry["name"])
    clean = re.sub(r"[^A-Za-z À-ſ]", "", entry["name"]).split()
    if len(clean) >= 2:
        initials = (clean[0][0] + clean[1][0]).upper()
    else:
        initials = clean[0][:2].upper()
    entry["initials"] = initials

with open(os.path.join(ROOT, "data.json"), "w", encoding="utf-8") as f:
    json.dump(DATA, f, ensure_ascii=False, indent=2)

print(f"Prepared {len(DATA)} entries.")
