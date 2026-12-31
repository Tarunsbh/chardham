def ul(*a): return "<ul>"+"".join(f"<li>{x}</li>" for x in a)+"</ul>"
def table(head,rows): return "<div class='tw'><table class='rt'><tr>"+"".join(f"<th>{h}</th>" for h in head)+"</tr>"+"".join("<tr>"+"".join(f"<td data-l='{h}'>{c}</td>" for h,c in zip(head,r))+"</tr>" for r in rows)+"</table></div>"
REG="https://registrationandtouristcare.uk.gov.in/"
HELI="https://heliyatra.irctc.co.in/"
G = {}
def g(slug,title,desc,secs,faq=()): G[slug]=dict(title=title,desc=desc,secs=secs,faq=list(faq))

g("char-dham-yatra-registration","Char Dham Yatra Registration Guide","How to register on the official Uttarakhand portal, documents, QR letter, offline counters and rules.",[
("Important",f"<div class='note'>Sending us a travel enquiry is <b>not</b> government registration. Every pilgrim must register officially.</div><p><a class='btn' href='{REG}' rel='noopener'>Open the official registration portal</a></p>"),
("Online registration","<ol><li>Open the portal or the Tourist Care Uttarakhand app.</li><li>Create a login with your mobile number.</li><li>Choose self, family or tour operator.</li><li>Create the tour with dates and Dhams.</li><li>Add each pilgrim with ID and photo details.</li><li>Download the registration letter with its QR code.</li></ol>"),
("Offline registration","<p>Counters are normally set up at Haridwar, Rishikesh and other points once the season begins. Locations change each year; check the portal before you go.</p>"),
("Documents",ul("Government photo ID (Aadhaar, voter ID, passport or driving licence)","Foreign nationals: passport and visa","Mobile number and emergency contact","Passport-size photo (helpful at counters)")),
("Rules to remember",ul("Carry the letter on your phone and on paper.","Dates and Dhams should match your actual plan.","The QR code is checked on the route and at the shrines.","Check the portal for any fee, limit or token system announced for the season.","Never share an OTP with a caller.")),
("Official helplines","<p>Uttarakhand Tourism: 0135-2559898, 0135-2552627, 0135-3520100. Toll-free 1364. Police 112. Ambulance 108.</p>")],
[("Is registration mandatory?","Yes, for pilgrims going to the Char Dham."),("When does 2027 registration open?","Not announced yet. Watch the official portal."),("Do children need registration?","Register every traveller and follow the portal's current age rules."),("Can your team register for me?","We can guide you. You must give accurate details and keep your own OTP private.")])

g("char-dham-yatra-route","Char Dham Yatra Route and Map","The clockwise route Yamunotri, Gangotri, Kedarnath, Badrinath with a day-wise outline.",[
("Order of travel","<p>Pilgrims traditionally go west to east: Yamunotri, Gangotri, Kedarnath, Badrinath.</p>"),
("Typical 10 to 12 day outline",table(["Day","Plan"],[["1","Haridwar or Rishikesh to Barkot"],["2","Yamunotri darshan, return to Barkot"],["3","Barkot to Uttarkashi"],["4","Gangotri darshan, return to Uttarkashi"],["5","Uttarkashi to Guptkashi"],["6","Trek to Kedarnath"],["7","Darshan, trek down to Guptkashi or Sonprayag area"],["8","To Badrinath via Chopta or Rudraprayag"],["9","Darshan and Mana"],["10","Badrinath to Rudraprayag"],["11","Return to Haridwar or Rishikesh"]])+"<p>A spare day is strongly advised for rain or road closures.</p>")])

g("char-dham-yatra-cost","Char Dham Yatra Cost Guide","What affects the price of a Char Dham trip and how to compare quotes.",[
("What makes up the cost",ul("Vehicle: shared coach, tempo traveller or private car","Nights and room category","Meals","Pony, palki or porter","Helicopter shuttle if chosen","Puja bookings, tips and personal spend")),
("What changes the price","<p>May and June cost more than September and October. Smaller groups and private cars cost more per person. Late booking limits choice.</p>"),
("Compare quotes properly",ul("Ask for hotel names or category and room sharing","Confirm which meals are included","Ask if vehicle charges cover every sightseeing point","Ask what happens if a road closes","Get cancellation terms in writing")),
("Why no price is listed","<p>We do not publish a figure we cannot honour. Send your dates and group size for a written quote.</p>")],
[("Are there hidden costs?","Ponies, extra nights from road closures and local jeeps are commonly left out of quotes. Ask about them.")])

for city,d,txt in [("delhi","Delhi","<p>Delhi to Haridwar or Rishikesh is about 5 to 7 hours by road; trains run to Haridwar, and flights to Dehradun's Jolly Grant airport. Overnight travel saves a day but leaves you tired for the first hill drive. Allow 12 to 13 days door to door.</p>"),
("haridwar","Haridwar","<p>Haridwar is the classic start: rail head, Ganga snan and many transport operators. Leave before dawn for Barkot. Allow 10 to 11 days for the circuit.</p>"),
("rishikesh","Rishikesh","<p>Rishikesh puts you a little closer to the hills and has bus services run by hill transport operators. Kedarnath and Badrinath only travellers should head out on the Devprayag road.</p>"),
("dehradun","Dehradun","<p>Fly into Jolly Grant airport and drive straight to Barkot or Rishikesh. Dehradun also connects to the Mussoorie road to the Yamuna valley. Good for senior travellers who want the shortest arrival.</p>")]:
    g(f"char-dham-yatra-from-{city}",f"Char Dham Yatra from {d}",f"How to start the Char Dham Yatra from {d}: arrival, first leg and days needed.",[("Starting from "+d,txt),("First leg",ul("Confirm registration","Check the weather and road status","Keep the first day's drive realistic","Carry medicines in your hand bag"))],
      [(f"How many days from {d}?",{"delhi":"Usually 12 to 13 including travel from Delhi.","haridwar":"Usually 10 to 11.","rishikesh":"Usually 10 to 11.","dehradun":"Usually 10 to 11."}[city])])

g("how-to-reach-char-dham","How to Reach Char Dham","Air, rail and road options to the Char Dham gateways.",[("By air",ul("Jolly Grant airport, Dehradun, is the nearest major airport")),("By rail",ul("Haridwar is the main station","Rishikesh (Yog Nagari) also has trains")),("By road","<p>All four circuits start by road from Haridwar, Rishikesh or Dehradun. Yamunotri and Kedarnath end on foot (or helicopter for Kedarnath).</p>")])
g("road-travel","Road Travel on the Char Dham Route","Driving tips, night restrictions and road safety for the hill route.",[("Road rules of thumb",ul("Hill kilometres are slow; plan 25 to 30 km per hour","Night driving is restricted on many stretches","Use drivers experienced in the hills","Check the district or police advisories each morning","Motion sickness: sit in front, eat light"))])
g("bus-travel","Char Dham by Bus","Bus travel for the yatra: where to board and what to expect.",[("Bus options","<p>State transport and hill operators run services from Haridwar and Rishikesh to the main road heads in season. Buses are the cheapest way but give least flexibility; you may need to change at junction towns.</p>"+ul("Book at official counters","Allow extra days","Keep luggage small"))])
g("private-taxi","Char Dham by Private Taxi","Hiring a taxi or tempo traveller for Char Dham.",[("Choosing a vehicle",table(["Group","Usual vehicle"],[["2 to 3","Sedan or compact SUV"],["4 to 6","SUV"],["7 to 14","Tempo traveller"],["15+","Coach"]])),("Check before hiring",ul("Commercial (yellow plate) registration and yatra permit","Driver's hill experience","What is included: fuel, toll, parking, driver stay"))])

g("best-time-to-visit-char-dham","Best Time for Char Dham Yatra","Month by month: crowds, rain and cold.",[("Season at a glance",table(["Months","Conditions"],[["Late Apr to May","Opening crowds, cold mornings, snow near Kedarnath possible"],["June","Peak crowds, long queues"],["July to August","Monsoon: landslides and closures"],["Sept to Oct","Clearer skies, fewer pilgrims, colder nights"],["Nov","Shrines close; very cold"]])),("Our general guidance","<p>Mid-September to mid-October suits many travellers. Those with school holidays should book May or June well ahead.</p>")])
g("char-dham-yatra-weather","Char Dham Weather and Safety","Weather patterns and what to do when conditions turn.",[("Typical pattern","<p>Temperatures fall with height. Even in June, nights at Kedarnath can be close to freezing. Forecasts change quickly.</p>"),("Before each day",ul("Check the India Meteorological Department forecast","Ask police or your driver about road status","Do not cross a slide or stream in spate","Keep one buffer day"))],[("What if a road closes?","Wait where officials direct. Do not try alternate paths. Buffer days protect your return tickets.")])

g("kedarnath-trek-guide","Kedarnath Trek Guide","Distance, preparation, pony and palki and safety on the Gaurikund to Kedarnath walk.",[("Overview","<p>Gaurikund to Kedarnath is about 16 to 18 km on the current route, with a large height gain. Fit walkers take 7 to 10 hours.</p>"),("Prepare",ul("Walk 45 to 60 minutes daily for 6 to 8 weeks","Add stairs or slopes twice a week","Wear broken-in shoes with grip")),("On the day",ul("Start early","Sip water often, eat small snacks","Carry poncho, warm layer, torch","Give way to mules on the hill side","Stop if dizzy or breathless at rest"))])
g("trekking-information","Char Dham Trekking Information","Every walk on the circuit and the side treks.",[("Walks",table(["Walk","Approx. one way","Level"],[["Janki Chatti to Yamunotri","6 km","Moderate to hard"],["Gaurikund to Kedarnath","16 to 18 km","Hard"],["Gangotri to Gaumukh","18 km","Hard, permit"],["Mana to Vasudhara","5 to 6 km","Moderate"],["Chopta to Tungnath","3.5 to 4 km","Moderate"]]))])

g("kedarnath-helicopter-booking-guide","Kedarnath Helicopter Booking Guide","Official IRCTC HeliYatra booking, helipads, reporting, baggage, cancellation and refunds.",[
("Only one authorised channel",f"<div class='note'>Kedarnath shuttle tickets are sold only on IRCTC HeliYatra. We do not sell or promise helicopter seats.</div><p><a class='btn' href='{HELI}' rel='noopener'>Open IRCTC HeliYatra</a></p>"),
("Helipads and 2026 reference fares",table(["Helipad","2026 round-trip fare (before fees)"],[["Sersi (Sirsi)","₹6,390"],["Phata","₹10,164"],["Guptkashi","₹12,762"]])+"<p>These are last season's reported figures. 2027 fares and booking dates are awaiting official announcement.</p>"),
("Booking steps","<ol><li>Complete yatra registration first.</li><li>Log in on HeliYatra.</li><li>Pick date, helipad and slot; enter each passenger's ID details.</li><li>Pay on the portal only and save the ticket.</li></ol>"),
("Passenger requirements and reporting",ul("Carry the same photo ID used to book","Body weight is checked; heavier passengers may be charged extra or moved to another flight","Report as early as your ticket says (at least an hour before is sensible)","Tell staff about medical conditions")),
("Baggage","<p>Very little is allowed. Carry one small bag with medicines and a warm layer, and check the limit printed on your ticket.</p>"),
("Weather, cancellation and refunds","<p>Flights stop in fog, rain or wind. Keep the next day free. Refund and rescheduling follow the terms on IRCTC HeliYatra at the time of booking; collect any weather cancellation proof the operator issues.</p>"),
("Fraud warning",ul("No WhatsApp seller can issue a shuttle ticket","Look for the exact address heliyatra.irctc.co.in","Do not pay to personal UPI IDs"))],
[("Can you book my helicopter ticket?","We can explain the process and plan the road trip around your ticket. Tickets must come from the official portal."),("Can I fly to Badrinath?","Some licensed operators sell charter packages from Dehradun. Verify the operator's approval before paying.")])

g("char-dham-packing-list","Char Dham Packing List","Clothing, shoes, rain gear, medicines and documents.",[
("Documents",ul("ID and registration letter (printed)","Helicopter and train tickets","Emergency contact card","Medical records and prescriptions")),
("Clothing and cold weather",ul("Thermal top and bottom","Fleece or sweater","Padded or windproof jacket","Warm cap, gloves, 3 to 4 pairs of socks","Modest, comfortable temple clothes")),
("Shoes",ul("Broken-in trekking shoes with grip","Slippers for stays","Spare laces")),
("Rain protection",ul("Full poncho","Waterproof bag cover","Plastic pouches for phone and documents")),
("First aid",ul("Regular medicines for the trip plus 3 spare days","Pain and fever medicine as your doctor advises","ORS sachets","Bandages, antiseptic, blister plasters","Motion sickness tablets if advised")),
("Useful extras",ul("Torch","Power bank","Reusable water bottle","Sunscreen and sunglasses","Walking stick"))])

g("char-dham-yatra-for-senior-citizens","Char Dham Yatra for Senior Citizens","Health checks, pacing and support for older pilgrims.",[
("Before booking",ul("Get a doctor's check for heart, lungs, BP and sugar","Carry a written medicine list","Consider Ek Dham or Do Dham first")),
("Plan gently",ul("Add rest days","Choose rooms on lower floors","Use palki, pony or helicopter where suitable","Travel with a family member")),
("Warning signs","<p>Chest pain, breathlessness at rest, confusion, blue lips or a severe headache need immediate medical help. Call 108 and descend as advised.</p>")],
[("Is there an age limit?","Check the current official advisory. Medical fitness matters more than age alone.")])

g("travel-tips","Char Dham Trip Tips","Practical tips for families, children, altitude, fitness, food, network, cash and emergencies.",[
("Top 10 tips",ul("Register before you leave","Keep one or two buffer days","Start every drive early","Book stays ahead for May and June","Pack layers, not one heavy coat","Carry cash","Download maps offline","Keep medicines on your person","Follow police and temple queues","Carry your waste back")),
("Families and children",ul("Check with a paediatrician before taking infants to altitude","Put a contact card in each child's pocket","Carry familiar snacks","Agree a meeting point in crowds")),
("Altitude awareness","<p>Headache, nausea and poor sleep can be early altitude sickness. Rest, hydrate, do not climb higher while symptoms persist, and get medical help if they worsen.</p>"),
("Fitness preparation",ul("Daily brisk walking for 6 to 8 weeks","Breathing exercises","Stair practice")),
("Medical preparation",ul("Doctor visit 4 to 6 weeks before","Travel insurance that covers high altitude and helicopter evacuation: read the terms")),
("Food and hydration","<p>Eat simple, hot vegetarian food. Drink safe water often. Avoid alcohol; the pilgrimage towns expect restraint.</p>"),
("Mobile connectivity","<p>Coverage is patchy. Postpaid and larger networks tend to work better, but do not rely on it near the shrines. Share your plan with family.</p>"),
("Cash and ATMs","<p>UPI fails when the network fails. Draw cash in Haridwar or Rishikesh.</p>"),
("Photography",ul("Photography inside sanctums is generally not allowed","Ask before photographing sadhus and locals","Do not fly drones without permission")),
("Emergency contacts","<p>Emergency 112. Ambulance 108. Fire 101. Women helpline 1090. Tourism helpline 0135-2559898. Toll-free 1364.</p>")])

g("panch-kedar","Panch Kedar","The five Shiva temples of Garhwal.",[("The five",table(["Temple","Part of Shiva worshipped"],[["Kedarnath","Hump"],["Tungnath","Arms"],["Rudranath","Face"],["Madhyamaheshwar","Navel"],["Kalpeshwar","Matted locks"]]))])
g("panch-badri","Panch Badri","The five Vishnu shrines of the Badri circuit.",[("The five",ul("Badri Vishal (Badrinath)","Yogadhyan Badri (Pandukeshwar)","Bhavishya Badri (near Tapovan, Joshimath)","Vriddha Badri (Animath)","Adi Badri (near Karnaprayag)"))])
g("panch-prayag","Panch Prayag","Five sacred confluences of the Alaknanda.",[("Downstream order",table(["Prayag","Rivers"],[["Vishnuprayag","Alaknanda and Dhauliganga"],["Nandprayag","Alaknanda and Nandakini"],["Karnaprayag","Alaknanda and Pindar"],["Rudraprayag","Alaknanda and Mandakini"],["Devprayag","Alaknanda and Bhagirathi"]]))])
g("uttarakhand-pilgrimage-circuits","Uttarakhand Pilgrimage Circuits","Add-on circuits around the Char Dham.",[("Circuits",ul("<a href='../panch-kedar/index.html'>Panch Kedar</a>","<a href='../panch-badri/index.html'>Panch Badri</a>","<a href='../panch-prayag/index.html'>Panch Prayag</a>","Hemkund Sahib (separate registration and season)","Haridwar and Rishikesh temples"))])

FAQS = {
"Dates and season":[("When will Char Dham Yatra 2027 start?","Official dates are awaiting announcement. By tradition Yamunotri and Gangotri open on Akshaya Tritiya, which falls on 9 May 2027."),("When are Kedarnath and Badrinath dates announced?","Badrinath's date is traditionally set on Basant Panchami and Kedarnath's on Maha Shivratri."),("When do the temples close?","Usually around Diwali and Bhai Dooj; Badrinath a little later. 2027 closing dates are not announced."),("What is the best month?","September to mid-October is calmer; May and June are busiest.")],
"Registration":[("Is registration compulsory?","Yes. Use the official Uttarakhand portal."),("Does your enquiry register me?","No."),("Can I register offline?","Counters open near the season; check the portal.")],
"Packages and cost":[("What does a package cost?","It depends on dates, group, vehicle and stay. We send a written quote."),("Do you take online payment on this site?","No. This site only takes enquiries."),("Can the itinerary be changed?","Yes, we plan around your needs.")],
"Duration and transport":[("How many days for all four Dhams?","About 10 to 12 from Haridwar."),("How long for Kedarnath and Badrinath?","About 6 to 7 days."),("Which vehicle should we take?","SUV for small families, tempo traveller for 7 to 14.")],
"Accommodation":[("Are rooms available near the shrines?","Limited and simple. Book early."),("Can you guarantee a particular hotel?","Only once confirmed to you in writing.")],
"Helicopter and trek":[("Where are Kedarnath shuttle tickets sold?","Only on IRCTC HeliYatra."),("Which Dhams need walking?","Yamunotri and Kedarnath."),("Are ponies available?","Yes, through registered counters.")],
"Seniors, families, children":[("Can seniors do the yatra?","Many do, with a medical check and slower pace."),("Can children go?","Yes with care; ask a paediatrician first for small children."),("Are wheelchairs usable?","Terrain is difficult. Tell us about mobility needs so we can advise honestly.")],
"Weather and safety":[("Is it safe in monsoon?","Landslide risk is high; we suggest avoiding July and August."),("What if weather cancels plans?","Keep buffer days and ask for written change terms.")],
"Temple darshan":[("Is there a dress code?","Dress modestly; remove footwear and leather items where asked."),("Can I take photos inside?","Generally no."),("Do you arrange VIP darshan?","We do not promise it. Use only official temple committee bookings.")],
"Cancellation":[("What is your cancellation policy?","Terms are given with your written quote before any payment."),("Are helicopter tickets refundable?","Follow IRCTC HeliYatra's terms.")],
"Preparation":[("How fit do I need to be?","Able to walk steadily for several hours if trekking."),("What should I pack?","Layers, rain gear, broken-in shoes, medicines and cash.")],
}
