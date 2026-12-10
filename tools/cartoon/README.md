# Cartoon post engine (zoodcart)
Reference implementation of the 2026-11-22 "friend-helps" Reel (reels/2026-11-22-friend-helps.mp4).
- scene.html: HTML/SVG scene rendered deterministically by `render(t)`: room background, cartoon characters
  (`character()` with expressions brow/mouth, lip-sync from audio amplitude, hand poses, anger/sweat/cloud/bulb/sparkles),
  browser checkout panel with cursor/clicks/errors/success, zoodcart virtual card, confetti, Persian subtitles with speaker pills, CTA end card.
  Fonts are loaded from ./font/package/fonts/ttf (run `npm pack vazirmatn` + extract in the work dir).
- build.py <workdir> preview <t1,t2,...> | video : computes timeline from clip durations (aud/<key>_f.wav), injects CUES/AMPS, renders frames with Playwright -> silent.mp4.
- mix.py: places dialogue clips + synthesized SFX -> final.mp4 (H.264 High, yuv420p, AAC).
Audio clips: one Gemini TTS request per line (tts/requests/DATE-<slug>-<key>.json), then trim silence + atempo=1.08.
Voices used: narrator Kore, main character Fenrir, friend Charon.
2026-11-23 "uni-apply" variant (scene_/build_2026-11-23-uni-apply.*): library background (procedural bookshelves), female lead with long hair
(`hairBack` option drawn behind the body + `hairLong`), `hairSpiky`, glasses on lead. Voices: Leda (Sara), Puck (Nima).
Tip: if total > 38 s, use atempo≈1.18 on the longest clips.
2026-11-24 STORY variant (scene_story_cafe.html + build_story_cafe.py + mix_story_cafe.py), 1080x1920, safe zone y 250..1600:
- Café background (`room()`: bricks, window with city, cup shelf, pendant lamps, "Café Luna" sign), counter in front (y 1290+) with small POS + coffee cup.
- Top panel (y 270..910) with header pill (`#stp` step badge + `#ht` title) and pages switched by events: hook (card + POS + "?"), zoodcart.ir page with card,
  Wallet screen (Add to Wallet button press -> card flies into stack -> Added check), POS close-up, 3 place badges (café / shop / hotel & travel).
- Reusable helpers: `posTerminal(x,y,scale,state 0 Tap|1 Processing|2 Approved,t)`, `phoneBig()`, `phoneInHand()`, contactless `arcs()`,
  hair styles `hairBob`+`beret`, `hairShortCurl`+`beardGrey`, `apronSvg` (option `apron`), option `hold` (prop drawn with the arms).
- IMPORTANT: inline SVG inside an rtl parent renders text-anchor start on the wrong side -> CSS `svg text{direction:ltr}` is set.
- Subtitles at top:1335 (end above 1600). Voices: narrator Kore, host Negar Aoede, barista Orus. Format F3, mode حضوری.
2026-11-25 STORY variant "trip-day" (scene_story_trip.html + build_story_trip.py + mix_story_trip.py), format F5 montage, mode سفر:
- 3 crossfading backgrounds (reusable): `bgAirport()` (window + taxiing `plane(x,y,sc)` + DEPARTURES board), `bgMetro()` (tiles, blue stripe, M sign, Metro/Line board),
  `bgBazaar()` (arches, souvenir shelves, striped awning, lanterns, "Souvenir Corner" sign). Opacity driven by E.s2/E.s3.
- Panel pages: hook route map with 3 pins + flying plane, hotel booking checkout (card auto-fill, "Pay & Book" -> "Booking confirmed"),
  metro `ticketMachine(x,y,sc,state,t,ticketK)` close-up (Tap -> Processing -> Approved, ticket slides out), POS close-up, badges آنلاین/حضوری/توی سفر.
- Scene label pills ("صحنه ۱/۲/۳") flash at each scene change. New looks: `capBlue`+`backpackStraps` (traveler), `hairBunGrey`+`scarfSvg` (shopkeeper), `phoneInHandS(h,glow,skin)`.
- TTS lines started with "صحنه‌ی اول/دوم/سوم" -> cut off with atrim (pause found via RMS) to stay < 35 s; better: don't voice scene labels. Voices: Kore, Puck (Arash), Zephyr (shopkeeper).
2026-11-25 REEL variant "grocery-tap" (scene_/build_/mix_2026-11-25-grocery-tap.*), mode حضوری, supermarket checkout abroad:
- `bgSupermarket()` (procedural product shelves "Aisle 1-3", ceiling lights, "Fresh Market" sign at y≈170), checkout counter with moving conveyor belt + groceries.
- `posTerminalX(x,y,sc,state,t,dt)` = posTerminal + state 3 "Declined" (red X, shake); `bankCard()` generic grey card attempt; `cardHold()`/`phoneHold()` props in hand;
  receipt strip printing from the counter POS after approval. 3 characters (friend slides in from left at E.minaIn). Looks: `hairQuiff`+`stubble`, `hairAuburn`(+headband)/`hairAuburnBack`, cashier `capRed`+`ponyBack`+`vestSvg`.
- Panel: POS close-up (card -> Declined x2 -> later phone -> Approved) and Wallet "Add to Wallet" page. SFX: declined buzz uses gt() (ffmpeg aevalsrc has no '>').
- Audio was long (~38 s): internal pauses compressed with silenceremove stop_periods=-1 (stop_silence=0.15) + atempo 1.18–1.24. Voices: Kore, Charon (Reza), Aoede (Mina), Zephyr (cashier).
2026-11-26 STORY variant "myth-vs-fact" (scene_story_myth.html + build_story_myth.py + mix_story_myth.py), format F4 quiz, mode آنلاین, coworking space:
- `bgCowork()` (big window with skyline, "Hub 9 · Cowork" sign at y≈940, pendant lamps, corner plants), wooden desk in front (y 1290+) with one shared `laptopBack(x,y,sc,lit)`
  between the characters (keep laptops OUT of the face area — a laptop in front of a character hid the mouth) + steaming mug.
- Panel pages: quiz hook (big "?" + pulsing باور/واقعیت buttons), myth card in HTML (`.myth`) + red `.stamp` "باور غلط!" slamming in (scale 2.2→1),
  foreign checkout (2 item rows AI plan / online course, card auto-fill, cursor, "Subscribe & Pay" → "Payment successful"), `giftCard()` + envelope with check,
  safety page: real "zoodcart.ir" row (lock + check) vs suspicious link row (shake, strike-through, red X) + shield line.
- `qCloud(x,y,k)` thought cloud with "?" over a confused character. New looks: `hairQuiffBrown`+`hoodStrings`+glasses (Behrad), headscarf `scarfBack(c)` (hairBack) + `scarfFront(c)` (hairSvg, with bangs) (Taraneh).
- Audio was ~39 s raw: internal pauses compressed (silenceremove stop_periods=-1 stop_silence=0.15) + atempo 1.10–1.30 → 33 s. Voices: Kore, Fenrir (Behrad), Leda (Taraneh). SFX: stamp thud.
2026-11-27 STORY variant "host" (scene_story_host.html + build_story_host.py + mix_story_host.py), format F2 host-to-viewer, mode حضوری:
- `bgStreet()` shopping street at dusk (sky gradient, far buildings, "Paper Moon Books" storefront left, street lamp, sidewalk), small street `vendingMachine()` right.
- `vendingMachine(x,y,sc,state 0 Tap|1 Processing|2 Approved,t,drop 0..1)` with contactless reader + can dropping into tray. `taxiInterior(t,state)` = back of front seat with TAXI strip, mounted posTerminal, side window with scrolling city.
- Host look: `hairCurlyTop` + `headset` mic + `jacketTrim` (option apron), counts places with a big yellow number bubble `#cnt` (۱/۲/۳) + pulsing highlight rect on the matching storefront (`#hl` layer).
- Panel pages: hook (phone + آنلاین check vs حضوری "?" flipping to check at E.no), 3 badges intro, Wallet "Add to Wallet", bookshop counter with small cashier `character()` inside the panel svg (sc .55, `hairRedBun`), vending close-up, taxi close-up. Keep the phone BESIDE the terminal screen, not over it.
- Audio ~35 s raw → pauses compressed + atempo 1.12–1.22 → 32.3 s. Voices: Kore, Orus (host Kian), Aoede (cashier).
2026-11-27 REEL variant "game-sofa" (scene_/build_/mix_2026-11-27-game-sofa.*), mode آنلاین, siblings on a living-room sofa at night buying a game on a foreign site:
- `bgLivingRoom()` (striped wallpaper, night window with moon/stars/skyline, floor lamp glow, abstract frame, plant, sofa back) + `sofaFront()` (seat cushions, arms, rug, coffee table with popcorn + game controller). Seated characters: torsos hidden by the seat, hands at y>200 disappear behind it.
- Panel pages: shop checkout (`gameCover()` invented "SKY DRIFT", card field, "Buy now", red "Payment failed" banner with shake x2, cursor), zoodcart.ir HTML page with 3 check rows (احراز هویت / شارژ با کارت بانکی / ویزا کارت آماده‌ست) ticking at E.k1..k3 + glowing card, checkout again with typed "VISA •••• 4826" autofill → "Payment successful" → `dlBar()` download progress.
- Looks: `hairTopBun` + hoodie strings (option apron) for Ava, `beanie` + `beardFull` + glasses for Pouya. Keep the phone hand y<200 so the arm is drawn in front of the torso (both hands >200 = arms behind body).
- Audio ~42 s raw → pauses compressed + atempo 1.12–1.2 → 38.3 s. Voices: Kore, Zephyr (Ava), Fenrir (Pouya). SFX: error buzz, check ticks, success beep.
2026-11-28 STORY variant "dinner" (scene_story_dinner.html + build_story_dinner.py + mix_story_dinner.py), format F1 dialogue, mode سفر, restaurant on a trip at night:
- `bgTrattoria(t)` (terracotta plaster wall, arched window with night street + moon, chalk MENU board right, twinkling string lights at y≈860–930, "Trattoria Sole" sign at y≈150 in the decorative top zone).
  Front: checkered tablecloth to the bottom (y 1290–1920), two pasta plates, lemonade glasses, flickering candle, "BILL" folder sliding in.
- 3 characters: Kaveh (`hairShortBlack` + `mustache` beard slot, teal shirt), Golnaz (`hairWavyBack`/`hairWavyFront` with pink band + `earrings` in extra), waiter (`hairSlick` + `waiterVest` with bow tie) sliding in from x 1300→870 for the tap and out after.
  `handPos(h,state,t,skin)` = small posTerminal held in the waiter's hand; `sweat(x,y,t)` drop for a worried face; `phoneHold()`, `bankCard()` copied in.
- Panel pages: restaurant bill (items appear, TOTAL as a bar, no prices) + big "?", bank card with red no-sign + "Not accepted", Wallet phone (card slides into stack → "Ready to tap") + Apple Pay / Google Pay text pills,
  POS close-up (Tap → Processing → Approved, phone stays to the right of the terminal), museum e-ticket "Paid online" (online + travel combo).
- Audio ~33 s raw → pauses compressed (stop_silence 0.15) + atempo 1.12 → 31.3 s. Voices: Kore, Charon (Kaveh), Leda (Golnaz), Puck (waiter). Video render takes >2 min → run with a long timeout.
2026-11-29 STORY variant "studio" (scene_story_studio.html + build_story_studio.py + mix_story_studio.py), format F2 host-to-viewer, mode آنلاین, home podcast studio:
- `bgStudio(t)` (navy wall, warm glow, `foam(x,y,cols,rows,c1,c2)` acoustic panels both sides, vinyl-record shelf + plant left, pulsing "ON AIR" sign right at y≈1205) — redrawn every frame (glow pulse).
  `studioFront(t)` in a #front layer above the host: wooden desk (y 1278+), boom-arm podcast mic left of the face (x≈350), steaming mug. (A laptop on the right hid the phone hand + ON AIR → removed.)
- Generic foreign checkout page `checkout(o,t)` (reusable for any online scenario): art tile + title/sub, card field typing "VISA •••• 4826" (p+.5 → tp-.5), purple button idle → spinner → green okTxt, click ring, cursor; `dark:true` for an app-style page.
  Arts: `artMusic(t)` (animated equalizer, invented "Wavely Premium"), `artDomain` (globe + www, with "Available" pill), `artTicket`. `eTicket(k,t)` e-ticket slide-up with `qr()` + green PAID stamp.
- Hook `hookArt(t)`: house → dashed arc → globe with icons (`iconNote`/`iconWww`/`iconTicket`) flying along. Intro badges via `badgeSvg(icon,bg)`. Final HTML page `pgK`: `.krow` check rows (KYC / فاکتور رسمی) + `.kmini` purple pills (حضوری با گوشی / توی سفر).
- Host look: `hairLongBack` + `hairSidePart` + over-ear `headphones` (coral), mustard shirt + `collarTrim`. Phone hand at [190,90] (y<200 → arm in front of torso).
- build: per scene E.pN/tN (=p+max(1.6,0.6·D))/kN (=t+0.8); E.q0..q2 for the KYC rows. Mix: typing ticks every 90 ms during autofill, click, double beep, stamp thud.
- Audio ~38 s raw → pauses compressed (stop_silence 0.15) + atempo 1.08–1.26 → 34.2 s. Voices: Kore, Zephyr (host Yalda).
2026-11-29 REEL variant "dutyfree" (scene_/build_/mix_2026-11-29-dutyfree.*), mode حضوری, airport duty-free shop before a flight (same flow/timeline as grocery-tap):
- `bgDutyFree()` (navy terminal ceiling + spot lights, "Sky Duty Free" sign at y≈170, sunset window band y 890–1160 with taxiing `plane()` in `#planeG`, perfume/chocolate shelf strip y 1174–1300),
  `gateBoard(t)` blinking "GATE B12 / BOARDING" in `#gateG` (drawn AFTER the window mullions, otherwise they cut the text), glass display counter with perfume bottles + gift box + "CHOCO" box.
- Looks: `hairWave` + glasses + `neckPillow` (travel pillow, via the apron slot so the neck covers its top) for Daniyal, `scarfBack/scarfFront('#0CA678')` for Shirin, cashier `hairSlick` + `vestNavy` (red bow tie + name tag).
  `giftBag(h)` "DUTY FREE" bag held in the left hand (hand y 160 → arms drawn in front).
- Audio: pauses compressed (stop_silence 0.15) + atempo 1.10 → 37.5 s. Voices: Kore, Puck (Daniyal), Leda (Shirin), Orus (cashier).
2026-11-30 STORY variant "campus" (scene_story_campus.html + build_story_campus.py + mix_story_campus.py), format F4 "می‌دونستی؟" quiz, mode حضوری, university canteen abroad (exchange students):
- `bgCanteen()` (mint wall + tile band, wide window y 900–1220 onto campus: generic columned hall, lawn, trees, clouds; "Uni Canteen" sign at y≈955, teal hanging lamps). Front: steel counter (y 1290+) with `tray(x,y,sc)` (salad plate, juice box, apple) + small counter `posTerminal(545,1172,0.46,state)` mirroring the panel POS state.
- Raha's phone hand is redrawn in the #fx layer during the tap so it stays above the counter POS. Confetti from the counter at E.ok.
- Panel pages: quiz hook (big "?" + فقط آنلاین / حضوری هم buttons), myth card «کارت مجازی فقط به درد خرید اینترنتی می‌خوره!» + stamp, Wallet (card slides in → Ready to tap, Google Pay / Apple Pay pills), POS close-up (Tap → Processing → Approved + phone right of the terminal),
  `placeBadge(x,y,k,icon 'cup'|'bag'|'plane',label,color)` ×3 (کافه/فروشگاه/سفر) + "Visa contactless" pill with arcs. `TR()` = centered rtl svg text helper.
- Looks: Sepehr `hairCurlyBlack` + glasses + `varsityTrim` (blue varsity jacket), Raha `ponyBackHigh`/`ponyFront` (high ponytail, yellow clip) + `backpackStrap`.
- Audio ~44 s raw → pauses compressed (stop_silence 0.15) + atempo 1.22–1.32 → 34.4 s (near the 35 s limit: keep future scripts to ~6 short lines). Voices: Kore, Fenrir (Sepehr), Aoede (Raha).
2026-12-01 STORY variant "hotel" (scene_story_hotel.html + build_story_hotel.py + mix_story_hotel.py), format F3 step-by-step, mode سفر, hotel reception abroad:
- `bgHotel()` (cream wallpaper, dark ceiling + gold chandelier in the top zone, wood-panel wall y 900–1290, 2 wall clocks + palm pot left, key cubbies right, "Hotel Aurora" plate at (540,960) — keep it ≤300 px wide so the lead's hat brim doesn't cover it).
  Front: marble-top wooden reception desk (y 1290+), `bell(x,y)`, counter `posTerminal(570,1172,.46)` mirroring the panel state, `suitcase(x,y,sc)` (handle above the desk, left), `keyCard(x,y,sc,rot)` "ROOM 304" sliding in after approval.
- Panel pages: hook = suitcase + 3 numbered step circles (خرید آنلاین / ولت گوشی / پرداخت حضوری) with dashed connectors; step 1 = studio `checkout()` with `artFlight` ("Flight booking", "Pay & Book" → "Booked") then `boardingPass(k,stampK,name)` (IKA → ABROAD, gate/seat, `qr()`, PAID stamp) over a dimmed page;
  step 2 = Wallet with "Add to Wallet" button press → card slides into stack → Ready to tap + Apple Pay / Google Pay pills; step 3 = POS close-up with "Hotel Aurora" label. Header `#stp` shows قدم ۱/۲/۳.
- Looks: Mahsa `hairPixie` + straw `sunHat` (in hairSvg) + yellow `scarfNeck` + earrings in extra; receptionist `hairSideBald` + `mustache` + glasses + `vestBurgundy` (gold name tag). Lead's phone hand redrawn in #fx during the tap (hand [330,90] reaches the counter POS).
- build: E.b/bt/bk/bp (checkout start/click/booked/boarding pass), w1, c (receptionist line), p/tap/ok, cta. Mix: typing ticks, click + double beep on booking, PAID thud, reception bell ding, tap click + approval beep.
- Audio: pauses compressed (stop_silence 0.15) + atempo 1.08 (1.14 on the 2 longest) → 31.7 s with 6 short lines. Voices: Kore, Leda (Mahsa), Charon (receptionist).
2026-12-01 REEL variant "gift-park" (scene_/build_/mix_2026-12-01-gift-park.*), mode آنلاین, two friends on a park bench on an autumn afternoon, sending an international gift card abroad from a phone (same flow/timeline as game-sofa):
- `bgPark()` (sky gradient + sun glow, clouds, far city silhouette, 2-tone grass, `tree(x,y,sc,c1,c2)` autumn trees, lamp post, sand path, leaves on grass, wooden bench back behind the characters),
  `benchFront(t)` (seat slats, iron arms/legs, steaming paper cup, tote bag), `legs(x,pantsCol,shoeCol)` drawn before the bench (seated characters seen from the front), `leaves(t)` falling leaves in #front.
- Seated on a bench: rest hands at y 300 (hidden behind the seat; 400 showed hands under the bench). `giftArt()` (teal box with ribbon + bow, "GIFT CARD" on a dark plate), `envelope(x,y,sc)` flying across while "Sending gift card..." → "Sent to Nazanin".
- Looks: Mehrnaz `hairLongSide`/`hairLongBack` + `knitScarf` (apron slot) + gold earrings in extra; Arman `hairCurlyBrown` + `stubble` + `jacketZip` (green jacket).
- Audio ~41 s raw → pauses compressed (stop_silence 0.15) + atempo 1.12–1.24 → 37.8 s (CTA tail 0.45 s). Voices: Kore, Aoede (Mehrnaz), Charon (Arman).
2026-12-02 STORY variant "kitchen" (scene_story_kitchen.html + build_story_kitchen.py + mix_story_kitchen.py), format F1 dialogue, mode آنلاین, home kitchen breakfast (father + daughter, AI tool subscription):
- `bgKitchen(t)` (upper wooden cabinets in the top zone y 0–260, sunny window y 900–1200 left with drifting clouds + hills + light beam, white tiled backsplash y 1220–1290, wall clock with moving hands right, jar shelf + red kettle with steam).
  Front: wooden breakfast table (y 1288+), shared `laptopBack(x,y,sc,lit 0|1|2)` in the middle (lit 2 = green glow on success, generic grey logo), `teaGlass(x,y,sc)` tea glasses with steam, bread basket, jam jar, teapot.
- Panel pages: hook/fail = custom checkout with "BANK CARD •••• 1290", Subscribe press (E.btn) → spinner → red "Card not accepted" banner + field shake (E.x), "?" bubble during hook;
  HTML zoodcart.ir page (`.zc`: url bar with svg lock, tilted glowing card, `.krow` check rows r1..r3 + "احراز هویت + فاکتور رسمی");
  studio `checkout()` with `artAI(t)` (invented "Brainy AI · Pro", pulsing sparkle) → "Subscription active"; Wallet phone + Apple Pay / Google Pay pills + yellow "حضوری، توی سفر" pill with `planeIcon(sc,c)` + arcs.
- Looks: Farhad `hairGreySides` (balding) + `mustacheGrey` + glasses + `cardigan` (apron slot, blue); Donya `hairBraidBack`/`hairBraidFront` + `braidFront` side braid over the shoulder (in extra) + `hoopEarrings`, teal shirt; hook: Donya holds a tea glass (hand y 150).
  Typing pose: handR [190,215±8], handL [-50,180∓8] (one hand y<200 so arms draw in front of the torso).
- Audio ~33 s raw: pauses compressed (stop_silence 0.15) + atempo 1.08×1.13 (narrator CTA 1.08 only) → 31.9 s. Voices: Kore, Orus (Farhad), Zephyr (Donya). SFX: typing ticks, clicks, error buzz, check ticks, success double beep.
2026-12-03 STORY variant "city-tap" (scene_story_citytap.html + build_story_citytap.py + mix_story_citytap.py), format F5 montage, mode حضوری, one shopping day in a city (morning/noon/dusk):
- 3 crossfading shop backgrounds (reusable): `bgBakery()` (striped cream wall, arched sunny window left, bread shelves right with `loaf()`/`croissant()`, baguettes, orange/white awning scallops under the top zone, "Boulangerie Soleil" plate at (560,960)),
  `bgBoutique()` (lilac wall, spotlight beams, rail with `garment(x,y,col,kind)` shirts/dresses, gold mirror, "Mode Atelier" pill), `bgFlorist(t)` (dusk window with skyline, twinkling string lights, `bucket()` flower buckets with `bloom()`, "Bloom Corner" pill; redrawn per frame).
- Each scene: own counter (`counter(op,top,body,props)` in render) + counter `posTerminal(640,1215,.42)` mirroring the panel state + bought item sliding to the lead after approval (`coffeeCup()`+`shopBag()`, `shopBag(...,'MODE')`, `bouquet()`). Lead's phone hand redrawn in #front during taps (handR [250,150]).
- Generic POS close-up page `shopPos({label,col,p,tap,ok},t)`: terminal left + receipt strip printing after approval, shop label pill, phone slides in from the right, Approved pill. Hook: street map with 3 shop pins and a sun travelling along the day arc. Wallet page as hotel + "Visa contactless" line.
- Shopkeepers: baker `bakerHat` + apronSvg (dark skin), boutique cashier `hairBuzz`+`beardShort`+`lanyard`, florist `hairCurlyWhite`+glasses+`apronGreen`. Lead Bardia `hairMessy` + olive bomber `bomberTrim`.
- Audio ~37.5 s with atempo 1.08 → pauses compressed (stop_silence 0.15) + atempo 1.12/1.2 → 32.6 s. Voices: Kore, Puck (Bardia), Aoede (baker). Scene pills صبح/ظهر/غروب.
2026-12-03 REEL variant "bazaar-lantern" (scene_/build_/mix_2026-12-03-bazaar-lantern.*), mode حضوری, lantern/souvenir shop in a bazaar on a trip (same flow/timeline as dutyfree):
- `bgLanternBazaar()` (vaulted brick top zone, 3 arched alcoves y 880–1300: hanging carpet left, small lantern shelf middle, ceramic plates/vases right, "Lantern Bazaar" sign at (540,965)) + `topLanterns(t)` in `#lampsG` (4 swaying glowing lanterns in the top zone + a string of small twinkling lanterns at y≈870).
  Reusable `lanternSvg(x,y,sc,c1,c2,glow,swing)` mosaic lantern; `lanternHold(h)` = lantern held in a hand (souvenir). Front: wooden counter with diamond-inlay panels, plate on stand, vase, counter POS + receipt.
- Wallet page now shows Apple Pay / Google Pay pills next to the "Wallet" title (Add button moved to y 180).
- Looks: Yasaman `hairCurlyLong`/`hairCurlyLongBack` (curly long hair + sunglasses on head) + gold earrings in extra (use `R.extra+=` for sweat/sparkles so earrings stay); Parisa `hairBobBrown`+`bucketHat`+`cameraStrap` (apron slot); shopkeeper `hairShortCurl`+`beardGrey`+`vestEmb` (green embroidered vest).
- Audio: pauses compressed (stop_silence 0.15) + atempo 1.10 (×1.09 extra on hook/d1/s1/cta) → 37.1 s. Voices: Kore, Zephyr (Yasaman), Leda (Parisa), Fenrir (shopkeeper).
2026-12-04 STORY variant "station" (scene_story_station.html + build_story_station.py + mix_story_station.py), format F2 host-to-viewer, mode سفر, train station hall abroad:
- `bgStation(t)` (sky + iron/glass arched roof grid, station clock with moving minute hand in the top zone at (540,150), stone wall y 880–1500, "Café Rail" kiosk left with striped awning + cups + coffee machine,
  `depBoard(t)` DEPARTURES board at (820,935) with blinking boarding bar, `museumPoster()` "City Museum" at (838,1135), platform floor with yellow tactile line at y 1600) — redrawn every frame.
  `kioskFront(st,t)` = kiosk counter ("COFFEE") + counter `posTerminal(300,1216,.36)` drawn ABOVE the barista (sc .5 inside the kiosk, lip-synced) and below the host. `rollCase(x,y,sc)` rolling suitcase with extended handle.
- Host Niloufar: `hairLongBackN` + `hairFringe` + `beretGreen`, `trenchCoat` (apron slot, belt + lapels), `pearlEar` in extra (use `pearlEar+sparkles(t)` at the end). Barista: `hairShaved`+`capKiosk`+`beardShortB`+`apronBrown`.
  Tap at the kiosk: host handL [-225,130] with `phoneHold` reaches the counter POS (world ≈ 350,1250); arcs at (312,1180).
- Panel pages: hook = dashed route + `rollCase` + 3 icon circles (`icGlobe`/`icCup`/`icMuseum`, reusable, also via `badgeSvg(ic,bg)`), intro badges, studio `checkout()` with `artTrain` ("RailGo · Tickets", Pay & Book → Booked) + `trainTicket(k,stampK,name)` (CENTRAL → RIVERSIDE, coach/seat, `qr()`, PAID stamp) over a dimmed page,
  Wallet ("Ready to tap"), citytap `shopPos()` for the station café (+ `coffeeCup`) and the museum (+ `museumTicket(x,y,sc)` "City Museum · ADMIT ONE"). Highlights pulse on board / kiosk / poster; number bubble `#cnt` at (690,925).
- build: E.p1/bt/bk/bp (online booking), w/add (wallet, within h3), p2/t2/k2 (café tap), c1 barista line, p3/t3/k3 (museum), cta. Mix: typing ticks, clicks, PAID thud, approval double beeps, whooshes.
- TTS run hung on "Install ffmpeg" (apt) for 18 min → cancel the run and re-dispatch tts.yml (workflow_dispatch) — the second run finished in ~2 min.
- Audio ~41 s raw → pauses compressed (stop_silence 0.15) + atempo 1.16–1.22 (barista 1.08) → 33.3 s. Voices: Kore, Leda (Niloufar), Charon (barista).
2026-12-05 STORY variant "quiz" (scene_story_quiz.html + build_story_quiz.py + mix_story_quiz.py), format F4 multiple-choice quiz, mode آنلاین, apartment balcony at sunset:
- `bgBalcony(t)` (dusk gradient sky + stars in the top zone, sun glow, drifting clouds, far + near skyline with lit windows, brick side walls x<70 / x>1010, twinkling string lights at y≈850–960, hanging plant pots) — redrawn every frame.
  `balconyFront(t)` = parapet (y 1296+) + two flower planter boxes with swaying flowers + steaming tea glass in the middle.
- Reusable `quizTile(x,y,flip,o)` flip card ("?" back → front with letter badge الف/ب/ج, icon, 2-line label, yellow selection ring `sel`, green check `ok`, bounce `hi`); icons `icCourse`/`icExam`/`icStream`; timer bar during the question;
  "جواب سامان" pill on the pick, green banner "هر سه گزینه درسته!" after the 3 checks. `howChain(t,[k1,k2,k3],items)` 3 circles with growing arrows (RTL, `icRial`/`icCharge`/`icGlobe`).
  studio `checkout()` with `artExam` ("English Test · Exam registration", Register & Pay → Registered) + `examPass(k,stampK,name)` confirmation card with `qr()` + PAID stamp over a dimmed page. `TR()` centered rtl text.
- Looks: Shiva `hairWavyBobBack`/`hairWavyBob` (auburn bob + yellow clip) + `knitVest` (apron slot) + `earDots`, holds `phoneHold(h,skin,lit)` like a quiz host; Saman `hairFlatTop` + `goatee` + `denimCollar` (denim jacket, white tee), dark skin.
- build: E.o1..o3 tile flips inside s1, pick (m1), all + c1..c3 (s2), how + h1..h3, p/tp/k/pass (m2), cta. Mix: flip whooshes, pick pop, correct ticks + chime, typing ticks, click, approval double beep, PAID thud.
- Audio ~36 s raw → pauses compressed (stop_silence 0.15) + atempo 1.08×1.14 (m1 ×1.05, CTA ×1.06) → 31.0 s with 6 lines. Voices: Kore, Aoede (Shiva), Orus (Saman). TTS finished within ~3 min.
2026-12-05 REEL variant "bus-domain" (scene_/build_/mix_2026-12-05-bus-domain.*), mode آنلاین, two friends seated on a city bus, renewing a website domain on a foreign registrar from a phone (same flow/timeline as gift-park):
- `bgBus(t)` (bus wall, 2 windows y 890..1180 with parallax scrolling city: far grey blocks + near colored `bldg()` + trees, swinging yellow straps, overhead bar, yellow pole at x 540, blue seat backs at x 370/730, floor with yellow edge) + `seatFront()` (seat cushion bench, frame, backpack on the floor); `legs()` at y 1350. Characters bob with `bump` (bus ride).
- Panel: `domainArt()` (globe + ".COM DOMAIN"), "Expires today" → "Active" pill, "Renew now" button, "Renewing domain..." progress → `okBadge()` (globe + green check). `globe(x,y,r,col)` reusable icon.
- Looks: Behnam `hairQuiff` + `hoodie` (apron slot) + glasses; Negar `hairPony`/`hairPonyBack` (pink headband) + `cardigan` + hoop earrings.
- Audio ~41.6 s raw → silenceremove stop_periods=-1 stop_threshold=-40dB stop_silence=0.1 + atempo 1.1–1.24 → 38.3 s. Voices: Kore, Puck (Behnam), Aoede (Negar). Cover at t≈28.4 (after confetti).
2026-12-06 STORY variant "gelato" (scene_story_gelato.html + build_story_gelato.py + mix_story_gelato.py), format F1 dialogue, mode حضوری, gelato shop "Gelato Nuvola" (grandma forgot her wallet, pays with the phone):
- `bgGelato()` (pastel pink stripes, mint/white scalloped awning + cloud-shaped "Gelato Nuvola" sign in the top zone, scoop pendant lamps, sprinkle-jar shelf y≈1000–1074, mint back counter y 1172+, waffle-cone stack + cone dispenser). Static, drawn once.
  `gelatoCase()` front = glass display case with 7 colored gelato tubs (y 1258–1390) + mint counter body with white slats. Counter `posTerminal(712,1150,.44)` mirrors the panel state.
- Reusable props: `coneHold(hand,[scoop,drip],skin)` cone held in a hand (skin 'none' = icon only), `walletIcon(x,y,sc)` brown wallet, `noSign(x,y,r,k)` red prohibition sign, `checkC(x,y,r,k)` green check circle, `sweat(x,y,t)`,
  `placeBadge2(x,y,k,icon 'web'|'tap'|'plane',label,color)` (globe / phone+arcs / plane) for the آنلاین / حضوری / سفر summary.
- Panel pages: hook (wallet + no-sign → arrow → phoneBig with check), order ticket "Gelato Nuvola" (Pistachio/Strawberry cones, TOTAL bar, no prices) + empty wallet with no-sign + «کیف پول جا مونده!», Wallet (card already added, Apple Pay first),
  POS close-up with shop label pill, places page + "Visa contactless · Apple Pay · Google Pay" pill (shown from m2 until the CTA at n2 + 45%).
- 3 characters: Ilia (grandson, `hairSwoop` + green overshirt `overshirtTee`) x 225, grandma Mahin (`hairBunSilverBack`/`hairSilver` + glasses + `shawlRose`+`pearls` + `wrinkles` extra, lavender cardigan) x 545 does the tap (handR [205,75] → counter POS; phone redrawn in #fx),
  server (`hairShortBlk`+`paperHat`, `apronPink` striped, dark skin, sc .76) x 880 holds two cones (hands [-110,30]/[150,70]) and hands them over at E.cone (Ilia left hand, Mahin left hand — right hands would collide in the middle).
- Audio ~39 s after the standard trim → second pass silenceremove stop_threshold=-38dB stop_silence=0.12 + atempo 1.08–1.24 → 33.0 s. Tap overlaps the server line (tap = p + max(1.2, 0.7·D)). Voices: Kore, Zephyr (Mahin), Fenrir (Ilia), Charon (server).
2026-12-07 STORY variant "seaside" (scene_story_seaside.html + build_story_seaside.py + mix_story_seaside.py), format F5 montage, mode سفر, one day of a seaside trip (morning/noon/dusk):
- 3 crossfading ANIMATED backgrounds (reusable, redrawn per frame while visible): `bgSeaTerrace(t)` (pergola with vines + bougainvillea in the top zone, white village on a hill with `whiteHouse()`, sea with moving `waves(y0,n,col,t,sp,amp)` + drifting `sailboat(x,y,sc,c)` + flapping `gull(x,y,sc,t)`, white terrace railing),
  `bgBeachKiosk(t)` (teal/white striped awning in the top zone, turquoise sea, sand, `umbrella()`, swaying `palm(x,y,sc,t)`, kiosk posts, "Kiosk Marea" pill), `bgPromenade(t)` (dusk sky + twinkling stars, sun reflection on the sea, glowing lamps, bike rack with `bike(x,y,sc,c)`, "Bike Rental" pill).
- Fronts: blue/white tiled terrace table (juice glass, croissant, `strawHat()`), striped turquoise kiosk counter (`lemonade()`+`sandwich()` sliding to the lead after approval), blue rental counter (`helmet()`, `keyTag()` "B7"). Counter POS at (640,1215,.42) as city-tap.
- Panel: coast map hook with 3 pins (boat / lemonade / bike) + sun arc; studio `checkout()` with `artBoat(t)` ("Sunset Bay Tours", Pay & Book → Booked) + `boatTicket(k,stampK)` (QR + PAID) over a dimmed page; citytap `shopPos()` ×2 (+ "Apple Pay · Google Pay" pill on the bike page); badges.
- Looks: Termeh `hairShoulderBack`/`hairShoulderFront` (sunglasses on the head) + `bretonStripes` (striped navy top + crossbody bag, apron slot) + `hoopGold`; vendor `hairAfro` (red bandana) + `hawaiiPrint` (yellow shirt); clerk `capOrange` (cap + long hair) + `vestRental`.
- Audio: standard trim + silenceremove stop_periods=-1 stop_threshold=-38dB stop_silence=0.12 + atempo 1.08×1.10–1.14 → 30.0 s with 6 lines. Voices: Kore, Aoede (Termeh), Puck (vendor). TTS done within ~4 min.
2026-12-07 REEL variant "ski-pass" (scene_/build_/mix_2026-12-07-ski-pass.*), mode حضوری, ski resort ticket counter on a winter trip (same flow/timeline as bazaar-lantern):
- `bgSkiLodge()` (horizontal log wall, roof beams + 2 warm wall lamps in the top zone, red "Snow Peak · Ski Pass" sign at (540,178) in the top zone — a sign at y≈965 was hidden by the lead's beanie,
  big window y 880–1300 with snowy mountains, pine trees, chairlift cable) + `liftSnow(t)` → `#liftG` moving red chairlift seats + `#snowG` falling snow (clipped to the window). Front: log counter with a snow-cap edge, brochure stand, steaming cocoa cup, counter POS + receipt.
- Looks: Sina `hairShortDark` + `beaniePom(c1,c2)` + `gogglesOnHat` (gradient `#gog`) + `skiJacket(c,c2)` (apron slot) + stubble, holds `helmetHold(h)`; after approval raises `skiPass(x,y,sc,rot)`.
  Elnaz `hairLongBlack`/`hairLongBlackBack` + `earmuffs` + `pufferJacket(c,c2)`; attendant `knitCap` + `mustacheB` + `fleeceVest`, dark skin. Panel phone ends at x 425 (beside the terminal, not over its screen).
- Audio ~40.5 s with atempo 1.08 → pauses compressed (stop_silence 0.12) + atempo 1.14 (1.2 on hook/s1/cta) → 37.2 s. Voices: Kore, Orus (Sina), Leda (Elnaz), Charon (attendant). TTS finished within ~3 min.
2026-12-08 STORY variant "lab" (scene_story_lab.html + build_story_lab.py + mix_story_lab.py), format F1 dialogue, mode آنلاین, university lab at night (conference registration + phishing tip):
- `bgLab(t)` (glass cabinets with bottles in the top zone, night window with moon/twinkling stars/city lights left, wall clock ~23:59 right, bubbling flask shelf, tiled band). Props: `flask(x,y,sc,col,t,bub)`, `beaker()`, `testTubes()`, `microscope()`; front = dark lab bench with cabinet doors + `laptopBack` (lit 3 = red glow on failure).
- New reusable page `mailPhish(t,{p,warn,off})`: suspicious email "Pay now" link + cursor drifting toward it → red "Suspicious link" stamp + shake at warn → green "Official conference website / Secure checkout" row at off. `lockIcon(x,y,sc,c)`, `CURSOR(x,y)`, `artConf(t)` (invented "BioFuture Conference 2027", atom icon), "Closes 23:59" deadline chip.
- Looks: Parmis `hairBunBack`/`hairBunFront` + `goggles` on the forehead + `studEar`, `labCoat` (apron slot, pens in pocket); Kamyar `hairCurlyDark` + `beardFull` + glasses + `labCoat` + `idBadge` (extra), dark skin.
- Timeline: pay page overlaps the end of the warning line (pay = max(off+0.9, k2end−1.3)) to save ~2 s. Audio 7 lines: standard trim + stop_silence 0.12 + atempo 1.08×1.06–1.22 → 34.6 s (tight: next time 6 lines). Voices: Kore, Leda (Parmis), Charon (Kamyar). TTS done within ~3 min.
2026-12-09 STORY variant "bookshop" (scene_story_bookshop.html + build_story_bookshop.py + mix_story_bookshop.py), format F3 step-by-step, mode حضوری, cozy bookshop abroad (built on the hotel F3 template):
- `bgBookshop()` (green striped wall, beam + 3 hanging lamps in the top zone, `shelfUnit(x,y,w,h,rows,seed)` tall shelves left/right filled by `bookRow(x0,x1,y,h,seed)` procedural spines (some tilted), arched lit window in the middle, globe, plant, rolling ladder, "Inkwell Books" plate at (540,960)).
  Front: wooden counter with panels, `bookStack(x,y,sc)`, yellow plant pot, counter posTerminal(570,1172,.46) mirroring the panel, `bookBag(x,y,sc)` paper bag "INKWELL" sliding to the customer after approval.
- Step 1 page = zoodcart.ir url bar (`lockIcon`) + tilted card with moving shine + 3 check rows (احراز هویت / شارژ با ریال / ویزا کارت آماده‌ست) at E.r1..r3; step 2 Wallet as hotel; step 3 POS close-up "Inkwell Books" + hint «گوشی رو نزدیک کن».
- Looks: Arin `hairUndercut` + glasses + `stubbleL` + `sweaterZig` (burgundy sweater, yellow zigzag); cashier `hairBraidsBack`/`hairBraidsFront` (twin braids, pink ties) + `cardiganMustard` (INKWELL name tag), dark skin.
- Audio: standard trim + stop_silence 0.12 (-38 dB) + atempo 1.08×1.10–1.20 → 29.5 s with 6 lines. Voices: Kore, Fenrir (Arin), Zephyr (cashier). TTS done within ~3 min.
2026-12-09 REEL variant "gate-hotel" (scene_/build_/mix_2026-12-09-gate-hotel.*), mode آنلاین, two friends at an airport departure gate, booking a hotel on a foreign booking site from a phone before boarding (same flow/timeline as bus-domain):
- `bgGate(t)` (terminal wall + ceiling light strips, big window y 900..1200 with sky/clouds/hills/control tower/tarmac and a taxiing `plane(x,y,sc)` (generic, no logo), mullions, "B12 BOARDING" blinking sign + "Gates B10-B14" sign at y 868, carpet, dark gate seat backs) + `gateFront()` (seat bench, metal legs, `suitcase(x,y,col)` rolling suitcase with tag).
- Panel: `hotelArt()` (orange card with `building(x,y,sc,c1,c2)` + "HOTEL AURORA" plate), "Not booked" → "Confirmed" pill, "Book now", "Confirming booking..." → `okBadge()` (building + green check).
- Looks: Ladan `hairCurly`/`hairCurlyBack` + `neckPillow` (apron slot, yellow travel pillow) + gold stud earrings; Kourosh `capRed` (hairSvg slot, cap with sideburns) + `stubble` + `denim` jacket over white tee + glasses, darker skin.
- Audio ~44 s raw → stop_silence 0.1 + atempo 1.1–1.22 → 39.1 s (CTA tail 0.35 s). Voices: Kore, Leda (Ladan), Orus (Kourosh). Cover at t≈26.6.
2026-12-10 STORY variant "nightmarket" (scene_story_nightmarket.html + build_story_nightmarket.py + mix_story_nightmarket.py), format F4 myth-vs-fact, mode سفر, street-food night market abroad (built on the campus F4 template):
- `bgNightMarket(t)` (night sky gradient + twinkling stars + moon, far city silhouette with lit windows, far stalls `farStall(x,y,w,c,label)` "DUMPLINGS"/"SKEWERS", warm glow, red/white striped canopy in the top zone, wooden posts, twinkling string bulbs y≈880–930,
  swaying `paperLantern(x,y,sc,c,swing,glow)` both sides, "Night Market" sign at (540,960)) — redrawn every frame. Front: wooden stall counter (y 1286+) with "Noodle Lane" plate, `noodlePot(x,y,t)` (with `steam(x,y,t,n,h)`), `skewers(x,y)`, `bowlsStack(x,y)`, counter posTerminal(600,1172,.46).
  Keep tall props away from faces (chopsticks/skewers crossed the characters' faces at first → shortened, pot moved to x 120, skewers to x 960).
- Vendor behind the counter (no line): `character()` sc .55 at (440,1170), `bandanaVendor` + `mustacheV` + `apronDark`; hands the noodle bowl (`bowlHold(h,t)`, reusable, steaming) at E.bowl to the lead's right hand.
- Myth «توی سفر خارجی کارت مجازی به کار نمیاد؛ فقط پول نقد!», hook buttons فقط پول نقد / با گوشی هم, Wallet (Apple Pay first), POS close-up with "Noodle Lane" pill top-left, places badges (بلیط و هتل / کافه / سوغاتی) + Visa contactless pill.
- Looks: Sahar `hairSaharBack`/`hairSaharFront` (long brown hair + pink headband) + `duffleToggles` (mustard duffle coat) + `starEar` earrings in extra (+ `sweat()` when worried); Navid `hairSpikyNavid` + `beardShortN` + `windZip` (teal windbreaker), darker skin.
- Audio: standard trim + stop_threshold -36dB stop_silence 0.1 + atempo 1.08×1.06–1.22, gaps 0.08 → 34.2 s with 7 lines (tight — prefer 6 lines). Voices: Kore, Aoede (Sahar), Puck (Navid). TTS done within ~4 min.
