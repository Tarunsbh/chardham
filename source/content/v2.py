from guides import g,G,ul,table,REG,HELI
from dhams import DHAMS
UCADA="https://ucada.in/"; BKTC="https://badrinath-kedarnath.gov.in/"; UKT="https://uttarakhandtourism.gov.in/"; IMD="https://mausam.imd.gov.in/"
def A(u,t): return f"<a href='{u}' rel='noopener'>{t}</a>"
def btn(u,t): return f"<a class='btn' href='{u}' rel='noopener' target='_blank'>{t}</a>"

g("char-dham-yatra-2027-guide","Char Dham Yatra 2027 Complete Guide","What is known about the 2027 season, what is not, and how to prepare.",[
("Short answer",f"<p>The Char Dham Yatra usually runs from late April or May to October or November. Official 2027 dates were not announced when this page was last checked on 31 December 2026. Registration is compulsory on the {A(REG,'official portal')}.</p>"),
("Plan in order",ul("Choose Char Dham, Do Dham or Ek Dham","See a doctor","Hold 10 to 12 days for all four, plus buffer","Register when the portal opens","Fix transport and rooms","Watch weather and road advisories")),
("Which circuit",table(["Circuit","Shrines","Typical days from Haridwar"],[["Char Dham","All four","10 to 12"],["Do Dham","Kedarnath and Badrinath","6 to 7"],["Do Dham","Yamunotri and Gangotri","6 to 7"],["Ek Dham","One shrine","3 to 5"]]))])
g("char-dham-closing-dates","Char Dham Closing Dates","How each shrine's closing day is fixed and what happens after.",[
("2027 status","<p>No 2027 closing date is announced. Checked 31 December 2026.</p>"),
("By tradition",table(["Dham","Closing is traditionally","Winter seat"],[["Yamunotri","Bhai Dooj","Kharsali"],["Gangotri","Annakut, the day after Diwali","Mukhba"],["Kedarnath","Bhai Dooj","Ukhimath"],["Badrinath","Date announced on Vijayadashami","Joshimath and Pandukeshwar"]])),
("2026 season","<p>Last season closed between 10 and 13 November 2026.</p>")])
g("char-dham-month-wise-weather","Char Dham Weather Month by Month","What to expect from April to November at the shrines.",[
("General pattern",table(["Month","At the shrines","Travel note"],[["April, May","Cold nights, snow possible near Kedarnath","Opening crowds"],["June","Mild days, cold nights","Peak demand"],["July, August","Heavy rain","Landslide risk; keep spare days"],["September","Rain easing","Good month for most"],["October","Clear and cold","Carry heavy woollens"],["November","Very cold","Closing weeks"],["December to March","Snowbound","High shrines closed"]])),
("Check the forecast",f"<p>These are general patterns, not a forecast. Check the {A(IMD,'India Meteorological Department')} before each travel day.</p>")])
g("medical-and-high-altitude","Medical Preparation and High Altitude","Health checks, acclimatisation and warning signs.",[
("Before travel",ul("Get a medical check, especially for heart, lung, BP, diabetes or pregnancy","Walk daily for several weeks","Carry prescriptions and enough medicine")),
("On the mountain",ul("Climb slowly and rest","Drink water; avoid alcohol and smoking","Do not ignore breathlessness at rest, chest pain, confusion or poor balance")),
("If unwell","<p>Stop climbing, go lower and get medical help at once. Call 108 for an ambulance. Follow health screening at yatra checkpoints.</p>")])
g("women-travelling-alone","Women Travelling Alone to Char Dham","Practical planning for solo women pilgrims.",[
("Plan",ul("Book the first two nights before you leave","Arrive in daylight","Share your itinerary and driver details with family","Choose registered taxis, ponies and porters")),
("Help","<p>Emergency 112, women helpline 1090. Police posts are set up along the route in season.</p>")])
g("children-on-char-dham","Travelling to Char Dham with Children","Whether to take children, and how to manage them.",[
("Think first","<p>Altitude, cold and long road days are hard on small children. Ask a paediatrician, and consider Badrinath or Gangotri, reached by road.</p>"),
("Manage",ul("Put a name and phone card on each child","Pack layers, snacks and their medicines","Plan shorter days","Watch for unusual sleepiness, headache or vomiting at height"))])
g("pony-and-palki-guide","Pony, Palki and Porter Guidance","Using animals and carriers on the Yamunotri and Kedarnath treks.",[
("Where","<p>Mainly from Janki Chatti to Yamunotri and from Gaurikund to Kedarnath.</p>"),
("Do",ul("Use the official counter and keep the slip","Agree one way or return","Check the animal looks fit","Keep your bag with essentials")),
("Do not",ul("Pay the full fare to a stranger on the road","Push an operator to hurry","Assume availability at peak times"))])
g("road-conditions-and-landslides","Road Conditions and Landslide Safety","How to check roads and what to do if one closes.",[
("Check daily",ul("Ask your driver and hotel each morning","Follow district police and disaster management updates","Check IMD warnings")),
("If stopped",ul("Wait in the vehicle away from slopes and riverbanks","Never cross a flowing debris patch","Turn back if told to")),
("Plan",ul("One or two buffer days","Daytime driving only","Flexible hotel terms"))])
g("mobile-network-atm-food","Mobile Network, Cash and Food","Staying connected, paying and eating on the route.",[
("Network","<p>Coverage is good in larger towns and patchy on treks and valley roads. A postpaid or locally strong SIM helps. Download maps and keep numbers on paper.</p>"),
("Cash","<p>ATMs are reliable in Haridwar, Rishikesh and district towns, fewer higher up, and may run out in peak season. UPI depends on the network, so carry small notes.</p>"),
("Food","<p>Simple vegetarian meals are the norm. Temple towns do not serve alcohol or meat. Eat freshly cooked food and drink safe water.</p>")])
g("clothing-and-medicine-checklist","Clothing, Medicines and First Aid","What to wear and what to keep in your medical pouch.",[
("Clothing",ul("Thermal base layers","Fleece and warm jacket","Rain jacket or poncho","Cap, gloves and woollen socks","Broken-in shoes with grip")),
("Medical pouch",ul("Your regular medicines","Pain and fever medicine your doctor approves","Oral rehydration salts","Bandages, antiseptic and blister care","A written list of allergies and conditions"))])
g("travel-insurance-guidance","Travel Insurance for Char Dham","What to check in a policy.",[
("Check the wording",ul("Cover at the altitude you will reach","Trekking included","Emergency evacuation, including helicopter","Pre-existing conditions","Trip delay and cancellation for weather")),
("Note","<p>We do not sell or recommend a particular policy.</p>")])
g("official-information","Official Char Dham Information","Government and temple committee websites, and what we are not.",[
("Official websites",f"<div class='off'><div><h3>Yatra registration</h3><p>Uttarakhand Tourist Care. Compulsory for pilgrims.</p>{btn(REG,'Register for Yatra')}</div><div><h3>Helicopter shuttle tickets</h3><p>IRCTC HeliYatra, the authorised portal for Kedarnath shuttle tickets.</p>{btn(HELI,'Visit Official HeliYatra Portal')}</div><div><h3>Civil aviation</h3><p>UCADA notices on helicopter services and charters.</p>{btn(UCADA,'Visit UCADA Official Website')}</div><div><h3>Temple committee</h3><p>Badrinath and Kedarnath temple committee.</p>{btn(BKTC,'Visit BKTC')}</div><div><h3>Uttarakhand Tourism</h3><p>State tourism information.</p>{btn(UKT,'Visit Tourism Website')}</div><div><h3>Weather</h3><p>Forecasts and warnings.</p>{btn(IMD,'Visit IMD')}</div></div>"),
("Who we are",ul("An independent private travel service","Not a government department","Not a temple committee","We do not issue registration certificates","Registration must be done on the government portal","Helicopter tickets must be checked and bought through the authorised portal","Dates, permits, weather and operating arrangements can change")),
("Last verified","<p>31 December 2026.</p>")])

G["kedarnath-helicopter-booking-guide"].update(title="Kedarnath Helicopter Booking Guide",desc="How the Kedarnath shuttle works, where it flies from, booking steps and scam prevention.",secs=[
("What the shuttle is","<p>A short helicopter service between designated helipads and Kedarnath, run by approved operators under official arrangements.</p>"),
("Helipads",table(["Helipad area","Note"],[["Guptkashi","Farthest of the three, largest town"],["Phata","Between Guptkashi and Sonprayag"],["Sersi","Closest of the three to Sonprayag"]])),
("Booking steps",f"<ol><li>Register for the yatra on the {A(REG,'official portal')}.</li><li>Watch {A(HELI,'IRCTC HeliYatra')} for the booking window.</li><li>Sign in there, choose helipad, date and slot, and enter passenger details.</li><li>Pay only on that portal and save the ticket.</li></ol>"),
("Documents and reporting",ul("Registration details","Government photo ID for each passenger","The printed or digital ticket","Arrive by the reporting time shown on your ticket")),
("Baggage and weight","<p>Only very small baggage is allowed, and passengers are weighed. Operators can charge more or refuse boarding under their weight rules. Read the current limits on the portal before booking.</p>"),
("Weather, cancellation and refunds","<p>Fog, wind and rain stop flights with little warning. Refunds and rescheduling follow the portal's published terms. Keep a spare day and a road or trek fallback.</p>"),
("Safety",ul("Follow ground staff","Approach and leave only when told, from the front or side","Never walk towards the tail","Secure caps and scarves")),
("Fares and dates","<p>Current-season fares and operating dates are published on the official portal. We do not quote them here.</p>")])
G["char-dham-yatra-registration"]["secs"]+=[("Documents to keep ready",ul("Aadhaar or other accepted photo ID; passport for foreigners","A working mobile number","Emergency contact","Travel dates and halts","Health details if asked")),("Registration questions",table(["Question","Answer"],[["Does your enquiry register me?","No"],["Is it needed for every pilgrim?","Yes, including children unless the portal states otherwise"],["Can rules change?","Yes. Follow the current portal instructions"]]))]

# fuller Dham pages
X={
"yamunotri":[("Routes",table(["From","Road route"],[["Haridwar","Dehradun or Mussoorie side, Barkot, Janki Chatti"],["Dehradun","Mussoorie, Barkot, Janki Chatti"]])),("Best time to visit","<p>May to June, or September to early November, subject to the official season.</p>"),("Suggested itinerary","<ol><li>Haridwar or Dehradun to Barkot</li><li>Drive to Janki Chatti, trek, darshan, return to Barkot</li><li>Return</li></ol>"),("Nearby","<p>Kharsali's Shani Dev temple and the Barkot valley.</p>")],
"gangotri":[("The river and the park","<p>The Bhagirathi runs past the temple. The town lies at the edge of Gangotri National Park, which protects high Himalayan forest, glaciers and wildlife.</p>"),("Temple visit or Gaumukh trek",table(["","Temple visit","Gaumukh and Tapovan"],[["Access","By road","Trek of about 18 km to Gaumukh from Gangotri; Tapovan lies beyond"],["Time","A few hours","Several days"],["Permit","Yatra registration","Forest permit, limited numbers"],["Fitness","Most pilgrims","Fit trekkers with a guide"]])),("Where to stay","<p>Uttarkashi, Harsil, or simple lodges at Gangotri.</p>"),("Suggested itinerary","<ol><li>Haridwar to Uttarkashi</li><li>Uttarkashi to Gangotri via Harsil, darshan, return to Harsil or Uttarkashi</li><li>Return</li></ol>")],
"kedarnath":[("Trek stages",table(["Stage","Approx. distance","Type"],[["Sonprayag to Gaurikund","5 km","Road, shared jeep"],["Gaurikund to Bheembali","about 6 km","Trek"],["Bheembali to Lincholi","about 5 km","Trek"],["Lincholi to Kedarnath","about 5 to 6 km","Trek"]])+"<p class='meta'>The path has been realigned in places over the years. Confirm the current distance locally.</p>"),("Where to sleep","<p>Guptkashi, Phata, Sersi or Sonprayag before the climb; dharamshalas or tents at Kedarnath, booked ahead.</p>"),("Medical preparation","<p>This is the hardest of the four visits. See a doctor first and read our <a href='../medical-and-high-altitude/index.html'>altitude guide</a>.</p>"),("Nearby","<p>Bhairavnath temple above Kedarnath, Triyuginarayan and Ukhimath.</p>"),("Suggested itinerary","<ol><li>Haridwar to Guptkashi</li><li>Trek and stay at Kedarnath</li><li>Morning darshan and descend</li><li>Return</li></ol>"),("Helicopter option",f"<p>Shuttle tickets are sold only on {A(HELI,'IRCTC HeliYatra')}.</p><a class='btn' href='../helicopter-yatra/index.html'>Helicopter guide</a>")],
"badrinath":[("Road access","<p>Vehicles reach Badrinath town through Rudraprayag, Chamoli and Joshimath. Road timings and closures can apply beyond Joshimath.</p>"),("Sacred spots",ul("Tapt Kund: hot spring bath before darshan","Brahma Kapal: rites for ancestors","Mana village and Vasudhara Falls","Charan Paduka, above the town")),("Where to stay","<p>Badrinath town, or Joshimath and Pandukeshwar on the way.</p>"),("Best time to visit","<p>May to June, or September to October, subject to the official season.</p>"),("Suggested itinerary","<ol><li>Haridwar to Joshimath</li><li>Joshimath to Badrinath, darshan</li><li>Mana, then drive to Rudraprayag</li><li>Return</li></ol>")]}
for k,v in X.items():
    have={h for h,_ in DHAMS[k]['sec']}
    DHAMS[k]['sec']+= [(h,c) for h,c in v if h not in have]
# slug: (recommended stay, season, nearby slugs)
PX={"rishikesh":("1 night","September to April is pleasant; May and June are busy","haridwar devprayag neelkanth-mahadev"),"haridwar":("1 night","All year; hot in May and June","rishikesh devprayag"),
"devprayag":("Short halt","March to June, September to November","rishikesh rudraprayag"),"rudraprayag":("Halt or 1 night","March to June, September to November","devprayag guptkashi joshimath"),
"guptkashi":("1 to 2 nights","Yatra season","phata sersi ukhimath"),"sonprayag":("1 night before the trek","Yatra season","gaurikund triyuginarayan"),"gaurikund":("Halt at trek start","Yatra season","sonprayag triyuginarayan"),
"phata":("1 to 2 nights for helicopter plans","Yatra season","guptkashi sersi"),"sersi":("1 to 2 nights for helicopter plans","Yatra season","phata sonprayag"),"uttarkashi":("1 to 2 nights","March to June, September to November","harsil gangotri-yatra"),
"barkot":("2 nights","April to June, September to November","janki-chatti kharsali"),"janki-chatti":("1 night if starting early","Yatra season","kharsali barkot"),"kharsali":("Short visit","Winter seat of Yamuna; yatra season and winter","janki-chatti barkot"),
"harsil":("1 to 2 nights","May to June, September to October","mukhba uttarkashi"),"mukhba":("Short visit","Winter seat of Ganga","harsil"),"gaumukh":("Multi-day trek","May to June, September to October","tapovan harsil"),"tapovan":("Multi-day trek","May to June, September to October","gaumukh"),
"triyuginarayan":("Half day","March to November","sonprayag gaurikund"),"joshimath":("1 night","April to June, September to November","auli pandukeshwar"),"mana-village":("Half day from Badrinath","Yatra season","vasudhara-falls pandukeshwar"),
"vasudhara-falls":("Half-day walk","May to October, weather permitting","mana-village"),"pandukeshwar":("Short halt","Yatra season and winter","joshimath mana-village"),"chopta":("1 to 2 nights","April to June, September to November","tungnath ukhimath"),"auli":("1 to 2 nights","Summer for meadows, winter for snow","joshimath")}
STAYCAT=[("Luxury hotels","The most comfortable rooms and service, mainly in Haridwar, Rishikesh and lower towns. Scarce near the shrines."),("Premium hotels","Private rooms with attached bath and dining in larger halts."),("Budget hotels","Clean basics; confirm hot water and bedding."),("Dharamshalas","Simple community-run lodging with house rules."),("Guest houses","Small and practical, including government-run options."),("Homestays","A family home with local food; good around Harsil and Guptkashi side."),("Camps","Tented stays in open valleys; check warmth and distance from the river."),("Riverside stays","Mostly Rishikesh and Uttarkashi side; check flood safety in monsoon."),("Family accommodation","Ask for connected or multi-bed rooms, lower floors and hot water.")]
GEO={"Haridwar":(29.95,78.16),"Rishikesh":(30.09,78.27),"Devprayag":(30.15,78.60),"Rudraprayag":(30.28,78.98),"Barkot":(30.81,78.21),"Yamunotri":(31.01,78.46),"Uttarkashi":(30.73,78.45),"Gangotri":(30.99,78.94),"Guptkashi":(30.52,79.08),"Sonprayag":(30.63,79.00),"Gaurikund":(30.66,79.03),"Kedarnath":(30.74,79.07),"Joshimath":(30.55,79.56),"Badrinath":(30.74,79.49)}
LAB={"Haridwar":(-14,6,"end"),"Rishikesh":(-14,-4,"end"),"Devprayag":(6,22,"start"),"Rudraprayag":(0,26,"middle"),"Barkot":(-14,6,"end"),"Yamunotri":(0,-16,"middle"),"Uttarkashi":(-14,6,"end"),"Gangotri":(0,-16,"middle"),"Guptkashi":(14,14,"start"),"Sonprayag":(-14,4,"end"),"Gaurikund":(14,4,"start"),"Kedarnath":(0,-16,"middle"),"Joshimath":(0,26,"middle"),"Badrinath":(0,-16,"middle")}
ROUTEMAPS={"char":("Complete Char Dham","Haridwar Barkot Yamunotri Barkot Uttarkashi Gangotri Uttarkashi Guptkashi Sonprayag Gaurikund Kedarnath Gaurikund Sonprayag Guptkashi Joshimath Badrinath Joshimath Rudraprayag Devprayag Rishikesh Haridwar","Barkot, Uttarkashi, Guptkashi, Kedarnath, Badrinath, Rudraprayag"),
"kb":("Kedarnath Badrinath","Haridwar Rishikesh Devprayag Rudraprayag Guptkashi Sonprayag Gaurikund Kedarnath Gaurikund Sonprayag Guptkashi Joshimath Badrinath Joshimath Rudraprayag Devprayag Rishikesh Haridwar","Guptkashi, Kedarnath, Badrinath, Rudraprayag"),
"gy":("Gangotri Yamunotri","Haridwar Barkot Yamunotri Barkot Uttarkashi Gangotri Uttarkashi Rishikesh Haridwar","Barkot, Uttarkashi"),
"k":("Kedarnath","Haridwar Rishikesh Devprayag Rudraprayag Guptkashi Sonprayag Gaurikund Kedarnath","Guptkashi, Kedarnath"),
"b":("Badrinath","Haridwar Rishikesh Devprayag Rudraprayag Joshimath Badrinath","Joshimath or Badrinath")}
TREK={("Barkot","Yamunotri"),("Yamunotri","Barkot"),("Gaurikund","Kedarnath"),("Kedarnath","Gaurikund")}
def rmap(key):
    title,seq,halts=ROUTEMAPS[key]; pts=seq.split()
    X_=lambda n:(GEO[n][1]-77.75)*440+10; Y=lambda n:(31.12-GEO[n][0])*500+30
    lines="".join(f"<line x1='{X_(a):.0f}' y1='{Y(a):.0f}' x2='{X_(b):.0f}' y2='{Y(b):.0f}' class='{'trek' if (a,b) in TREK else 'road'}'/>" for a,b in zip(pts,pts[1:]))
    dots="".join(f"<circle cx='{X_(n):.0f}' cy='{Y(n):.0f}' r='7'/><text x='{X_(n)+LAB[n][0]:.0f}' y='{Y(n)+LAB[n][1]:.0f}' text-anchor='{LAB[n][2]}'>{n}</text>" for n in dict.fromkeys(pts))
    return (f"<figure class='rmap'><figcaption><b>{title} route</b></figcaption><div><svg viewBox='0 0 850 660' role='img' aria-label='{title} route: {' to '.join(pts)}'>{lines}{dots}</svg></div><p class='meta'>Stops placed by approximate coordinates; lines show order, not the road's shape. Solid: road. Dotted: includes a trek (Yamunotri leg is road to Janki Chatti, then on foot). Suggested halts: {halts}.</p></figure>")
g("char-dham-route-maps","Char Dham Route Maps","Maps for the full circuit, Do Dham and single-Dham routes with halts.",[(ROUTEMAPS[k][0],rmap(k)) for k in ROUTEMAPS])
