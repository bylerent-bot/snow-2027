"""Builds index.html from TRIPS below. Edit the words here, then run: python3 build.py"""
import json, html
C = json.load(open("credits.json"))
E = html.escape
URL = "https://bylerent-bot.github.io/snow-2027/"
D = "?check_in=2027-02-20&check_out=2027-02-27&adults=8&children=2"
AIR = "https://www.airbnb.com/rooms/"
FLY = "https://www.google.com/travel/flights?q=Flights%20from%20{}%20to%20{}%20on%202027-02-20%20through%202027-02-27&curr=USD"
PCM = "https://www.parkcitymountain.com/explore-the-resort/activities/winter-activities"
DV = "https://www.deervalley.com/things-to-do/activities/childrens-center"
KIDS = "https://www.jacksonhole.com/mountain-sports-school/children-lessons"
KING = "https://snowkingmountain.com/activities/"
def a(t, u): return f'<a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a>'
def fly(to, aus, orf, ric): return f'{a("Austin", FLY.format("AUS", to))} {aus}<br>{a("Norfolk", FLY.format("ORF", to))} {orf}<br>{a("Richmond", FLY.format("RIC", to))} {ric}'
TRIPS = [
 dict(id="park-city", name="Park City, Utah", hero="pc_hero", intro="An old mining town with a ski lift off Main Street.",
  facts=[("House", a("Old Town house", AIR + "1006612548097962631" + D) + "<br>6 bedrooms, 2.5 baths, hot tub, 4 blocks to the slopes, $10,478"),
         ("Flights", fly("SLC", "$297, nonstop", "$419, one stop", "$381, one stop")),
         ("Airport", "Salt Lake City, 35 to 45 minutes away"),
         ("Lift ticket", a("$209 a day", "https://www.parkcitymountain.com/plan-your-trip/lift-access/tickets.aspx") + " for adults, if bought by January 26"),
         ("Kids' camp", a("Deer Valley Children's Center", DV) + "<br>Not a ski program. 2 months to 12 years, 8:30 to 4:30, $215 to $230. Reserve ahead.")],
  days=[("Sat", "Feb 20", "Arrive", "Dinner on Main Street.", [("pc_main", "Main Street", "https://www.visitparkcity.com/things-to-do/")]),
   ("Sun", "Feb 21", "Easy first day", "Main Street, the " + a("town museum", "https://parkcityhistory.org/") + ", the " + a("mountain coaster", PCM + "/alpine-coaster-winter.aspx") + " and the " + a("scenic gondola", PCM + ".aspx") + ". Skiers can start here or wait for Monday.", [("pc_lift", "Town Lift over Main Street", "https://www.parkcitymountain.com/")]),
   ("Mon", "Feb 22", "Ski day", "Skiing and snowboarding at Park City Mountain. Kids at " + a("day camp", DV) + ". Everyone else has the day in town.", [("pc_ride", "Park City Mountain", "https://www.parkcitymountain.com/")]),
   ("Tue", "Feb 23", "Midway, all together", a("Snow tubing", "https://utaholympiclegacy.org/activity/winter-tubing/") + " (ages 3 and up), then a warm swim inside the " + a("Homestead Crater", "https://homesteadmidwayutah.com/adventures/crater/") + ", $30.", [("pc_midway", "Midway", "https://en.wikipedia.org/wiki/Midway,_Utah")]),
   ("Wed", "Feb 24", "Utah Olympic Park", "Olympic museum and a real " + a("bobsled run", "https://utaholympiclegacy.org/activity/winter-bobsled-experience/") + " (ages 13 and up, $225). Or ski.", [("pc_uop", "Utah Olympic Park", "https://utaholympiclegacy.org/")]),
   ("Thu", "Feb 25", "Ski day", "Second day on the mountain, second day of " + a("camp", DV) + " for the kids. " + a("Sleigh ride and dinner", "https://www.snowedinnsleigh.com/") + " that night, all ages.", []),
   ("Fri", "Feb 26", "Salt Lake City", "A day in the city. Or one last ski day.", [("slc", "Salt Lake City", "https://www.visitsaltlake.com/")]),
   ("Sat", "Feb 27", "Fly home", "", [])]),
 dict(id="jackson-hole", name="Jackson Hole, Wyoming", hero="jh_hero", intro="A western town below the Tetons, with its own ski hill.",
  facts=[("In town", a("4-bedroom townhouse", AIR + "46513694" + D) + " $4,799, plus " + a("3-bedroom condo", AIR + "1247083016343596937" + D.replace("adults=8&children=2", "adults=5")) + " $3,014<br>Both near Snow King and downtown"),
         ("Or one house", a("5-bedroom house", AIR + "16014329" + D) + "<br>Hot tub, about 6 miles from town on the bus line, $13,480"),
         ("Flights", fly("JAC", "$529, one stop", "$569, one stop", "$569, one stop")),
         ("Airport", "20 minutes from town"),
         ("Kids' camp", a("Kids Ranch", KIDS) + "<br>Ski and snowboard lessons, ages 3 to 7, 9 to 3, $275 to $449 plus rentals and lift ticket")],
  days=[("Sat", "Feb 20", "Arrive", "Dinner around Town Square.", [("jh_arch", "Town Square", "https://visitjacksonhole.com/plan/places"), ("jh_bar", "Million Dollar Cowboy Bar", "https://www.milliondollarcowboybar.com/")]),
   ("Sun", "Feb 21", "Snow King", "The ski hill in town. Ski or snowboard, " + a("snow tubing", KING + "king-tubes/") + " (42 inches and up), a " + a("mountain coaster", KING + "cowboy-coaster/") + " (38 inches and up to ride along) and a " + a("gondola", KING + "scenic-gondola-ride/") + ".", [("jh_king", "Snow King Mountain", "https://snowkingmountain.com/")]),
   ("Mon", "Feb 22", "Elk sleigh ride and hot springs", "Sleigh $43, ages 5 to 12 $28, under 5 free. " + a("Astoria Hot Springs", "https://astoriahotspringspark.org/hot-springs/") + " about $26.", [("jh_sleigh", "National Elk Refuge sleigh ride", "https://nersleighrides.com/rates-and-location")]),
   ("Tue", "Feb 23", "Ski day", "Skiing and snowboarding at Jackson Hole Mountain Resort, 30 minutes from town. Kids at " + a("Kids Ranch", KIDS) + ". The tram takes non-skiers up too, $60.", [("jh_ski", "Jackson Hole Mountain Resort", "https://www.jacksonhole.com/"), ("jh_tram", "Aerial tram", "https://www.jacksonhole.com/lift-tickets")]),
   ("Wed", "Feb 24", "Dog sledding", "Half day with lunch. Call first about small children. Or ski.", [("dogs", "Dog sledding", "https://jhsleddog.com/dog-sled-tours-jackson-wyoming/")]),
   ("Thu", "Feb 25", "Ski day", "Second day at the big mountain, or Snow King in town. For everyone else, the " + a("wildlife art museum", "https://www.wildlifeart.org/visit/plan") + ", $18.", []),
   ("Fri", "Feb 26", "Free day", "Shops around Town Square, or one last ski day.", []),
   ("Sat", "Feb 27", "Fly home", "", [])]),
]
def shot(p, label, link):
    return f'<a class="shot" href="{E(link)}" target="_blank" rel="noopener"><img src="img/{p}.jpg" alt="{E(label)}" width="960" height="640" loading="lazy"><span>{E(label)}</span></a>'
def day(d, dt, t, l, ph):
    return (f'<section class="day"><p class="date"><b>{d}</b> {dt}</p><div><h3>{E(t)}</h3>' + (f"<p>{l}</p>" if l else "")
      + (f'<div class="shots n{len(ph)}">' + "".join(shot(*x) for x in ph) + "</div>" if ph else "") + "</div></section>")
def trip(t):
    return (f'<article id="{t["id"]}"><img class="hero" src="img/{t["hero"]}.jpg" alt="{E(t["name"])}" width="960" height="640"><div class="wrap"><h2>{E(t["name"])}</h2><p class="soft">{E(t["intro"])}</p><dl>'
      + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in t["facts"]) + "</dl>" + "".join(day(*x) for x in t["days"]) + "</div></article>")
used = [k for t in TRIPS for k in [t["hero"]] + [x[0] for d in t["days"] for x in d[4]]]
cred = "".join(f'<li>{a(C[k]["by"], C[k]["page"])}, {E(C[k]["lic"])}</li>' for k in used)
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Snow trip, February 2027</title>
<meta property="og:title" content="Snow trip, February 20 to 27"><meta property="og:description" content="Park City or Jackson Hole"><meta property="og:image" content="{URL}img/share.jpg"><meta property="og:url" content="{URL}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">
<style>
:root{{--ink:#1d2a30;--soft:#586870;--line:#d5dcdf;--red:#94402f;--bg:#f5f7f7}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;-webkit-text-size-adjust:100%}}
a{{color:var(--red)}}img{{display:block;width:100%;height:auto}}p{{margin:0}}
.wrap,.head{{max-width:760px;margin:0 auto;padding:0 20px}}
.hero{{height:min(42vh,440px);object-fit:cover;object-position:50% 40%}}
.head{{padding-top:22px;padding-bottom:6px}}h1{{font-size:clamp(30px,8vw,44px);line-height:1.08;letter-spacing:-.02em;margin:0 0 6px}}
.head p,.day p,.soft{{color:var(--soft)}}
dl{{margin:20px 0 8px;border-top:1px solid var(--line)}}dl div{{display:grid;grid-template-columns:92px 1fr;padding:12px 0;border-bottom:1px solid var(--line)}}
dt{{color:var(--soft)}}dd{{margin:0}}dd a{{font-weight:600}}
.day{{display:grid;grid-template-columns:64px 1fr;gap:12px;padding:24px 0;border-bottom:1px solid var(--line)}}
.day .date{{font-size:15px;line-height:1.3;padding-top:3px}}.date b{{display:block;color:var(--red);font-size:17px}}
h2{{font-size:clamp(26px,7vw,36px);line-height:1.1;letter-spacing:-.015em;margin:22px 0 4px}}h3{{font-size:21px;line-height:1.2;margin:0 0 3px}}article{{padding-bottom:36px}}.pick{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:18px 0 26px}}
.shots{{display:grid;gap:10px;margin-top:12px}}.n2,.n4{{grid-template-columns:1fr 1fr}}.n3{{grid-template-columns:1fr 1fr}}.n3 .shot:first-child{{grid-column:1/-1}}
.shot{{display:block;text-decoration:none;font-weight:600;font-size:15px;line-height:1.25}}.shot img{{border-radius:8px;aspect-ratio:3/2;object-fit:cover}}.shot span{{display:block;padding:7px 0 2px;text-decoration:underline;text-underline-offset:3px}}
a:focus-visible{{outline:3px solid var(--red);outline-offset:3px}}
details{{padding:22px 0 40px;color:var(--soft);font-size:14px}}summary{{cursor:pointer;padding:6px 0}}ul{{padding-left:18px}}
</style></head><body>
<header class="head"><h1>Snow trip</h1><p>February 20 to 27, 2027. Two options, nothing booked yet.</p><p>Skiing is optional every day, so people can trade off.</p>
<nav class="pick"><a class="shot" href="#park-city"><img src="img/pc_hero.jpg" alt="" width="960" height="640"><span>Park City</span></a><a class="shot" href="#jackson-hole"><img src="img/jh_hero.jpg" alt="" width="960" height="640"><span>Jackson Hole</span></a></nav></header>
<main>{"".join(trip(t) for t in TRIPS)}</main>
<div class="wrap"><p class="soft">Prices are from December 26. House photos are at the links.</p><details><summary>Photo credits</summary><p>Photos are cropped to fit. The dog sledding photo was taken in Quebec.</p><ul>{cred}</ul></details></div></body></html>'''
open("index.html", "w").write(page)
