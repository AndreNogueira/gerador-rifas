# Changelog (English summary)

Translated summary of `../CHANGELOG.md`: same versions, sections and items, shorter. The full text is in Portuguese.

## 4.0.0 — 2026-12-19

### New
- **Worked-example guide**: new page (`/exemplo-de-rifa-resolvido`) with a full, real case from start to finish — a school's Christmas raffle, with the goal, the price, the print run, series per class, three weeks of selling and the draw, all with real numbers.
- **"Raffle or another way" guide**: new page (`/rifa-ou-outra-forma-de-angariar-fundos`) comparing a raffle with a bake sale, crowdfunding and extra dues — the effort, return and accountability of each method.
- **Promotional link on the QR verification page**: the page that confirms a ticket's code (`/v/<code>`) now also shows a link to the site, inviting whoever sees it to create their own raffle for free.
- **Optional signature on the ticket**: new checkbox (off by default) that shows the site's address in a small line at the bottom of each ticket, so whoever photographs or keeps the ticket can also find the generator.
- **New home page**: `/` now explains the service; the generator moves to `/criar`, with redirects from old links.
- **Reorganised top menu** by category (Create, Learn, Tools), now spanning the full width of the header.
- **Cookie notice**: language, theme and contrast are now stored in cookies, with a discreet notice the first time.
- **Activity calendar**: new tool to plan several days of the week, each with its own settings.
- **Numbered labels with a custom template**: size and format of your choice, automatic numbering.
- **Blog** at `/blog`, in 23 languages, with the first article published.
- **Party poster**: new generator in A4/A3/A2 built from the price list, with the event's schedule.
- **Read the drawn number aloud**: button on the Draw page.
- **Winner's card**: a PDF with the prize, the drawn number and the verification QR code.
- **Order sheet for the printer**: a one-page PDF with the batch's specifications.
- **Ready-made WhatsApp message** to the buyer, with the ticket number and draw time.
- **Cash sales reconciliation** in the profitability calculator.
- **Raffle with several prizes**, each with its own verifiable seed.
- **API: self-service signup** for keys with a small quota, without contacting the owner.
- **API: callback at the end of the batch**, instead of only periodic polling.
- **API: request window, idempotency key, cost-free validation, and vouchers/labels per batch**.
- **API promotion page** (`/api-publica`, linked in the footer), explaining what it's for and linking to the Swagger docs, where a key can already be requested.
- **My saves**: a new button saves the template, digits and all options under a name, for reuse later — everything stays only in your browser, never on the server. You can also request a 90-day code to carry the options (not the files) to another device.

### Improved
- **Tutorial and Help unified** into one section.
- **Admin panel**: the daily records table is now paginated.
- **Report emails unified**; more countries and bots now show up named in the stats.
- **Paper sheet estimate** in the summary, before generating.
- **Licence notice** in the generator's first step.
- **API: request-limit headers** on every response.
- **Session-expiry warning**: in the "Create" step, a discreet notice warns when only a few minutes are left before expiring from inactivity, with a button to continue without losing your work.
- **Richer home page**: the landing ("/") gains a 3-step "how it works" section, highlights (verifiable draw, series and colours, 22 languages, no account or watermark), use cases linked to the real guides (schools, associations, clubs, firefighters, parties, churches) and an FAQ summary, before the final call to create your raffle.
- **Home page with images**: the numbered sheet, a view of the tool in each step and designs from the gallery; shorter text, the 30,000-number limit stated correctly and a final button that stands out. The images follow the chosen language (sample tickets and the picture shown when the link is shared too), and there is a place to share on social media and leave a comment.
- **No more Microsoft Clarity**: the site no longer uses this visit-analysis tool, which set third-party cookies.
- **Draw seed**: guides, help and FAQ now recommend drand's public randomness instead of the lottery.

### Fixed
- **Gallery tickets in the chosen language**: "No.", "Name:", "Tel.:" and the sample text always came out in Portuguese. The letters "Đ", "Ď" and "ď" no longer print as a square. The thumbnails in the design picker follow the language too.
- **A safer site**: new limits for huge files and images, malformed PDFs and too many requests. IP addresses no longer appear in the server logs, and the QR page warns that a copied ticket shows the same code.

## 3.104.0 — 2026-12-04

### New
- **Error glossary in the admin panel** ("Errors" tab): each error-book signature now gets a plain-language explanation of what it usually means and whether the owner can ignore it or needs to check the code, next to the type, route, class and site already shown. No new data: it only interprets what the panel already had.

## 3.103.0 — 2026-12-03

### Improved
- **More countries and named bots in the stats:** the daily report and admin panel now show the name of any country (previously only about 20 had one) and, for bot visits, the name of known bots (Googlebot, Bingbot, Facebook, AhrefsBot, SemrushBot, PetalBot, Applebot, DuckDuckBot, or "Other bot"). The raw browser string is never stored: only this closed-list name reaches the stats.

## 3.102.0 — 2026-12-03

### New
- **New FAQ page** (`/perguntas-frequentes`, in the "Help" menu): 12 real questions and answers about the service — free or not, accounts, what happens to uploaded files, number and size limits, what the ticket's QR code proves, how the draw is verifiable, mobile and app install, languages, the Windows app and raffle licensing. In all 23 languages, with `FAQPage` structured data for search engines.

## 3.101.0 — 2026-12-03

### New
- **Raffle profitability calculator** (`/calculadora-de-rifa`): a browser-only planning tool to work out the profit before setting the ticket price — enter the cost of the prizes, other costs, the ticket price and how many you expect to sell, and see the revenue, the profit and how many tickets you need to sell just to cover the costs.

## 3.100.0 — 2026-12-03

### New
- **New raffle terms glossary** (`/glossario-de-rifas`): a reference page that explains, in plain language, the terms used on the site and in the generator — series and prefix, stub, bleed, control sheet, verifiable draw and its seed, design gallery, template, crop marks, verification QR code, number to skip, sheet vs. ticket, API batch, price list, token voucher, the digits file, pickup tags and the template editor. Linked from the "Help" menu and the "How to" index.

## 3.98.0 — 2026-11-28

### Improved
- **Association raffle guide rewritten**: no longer names other audiences (clubs, fire brigades) in its own intro; now covers the board that answers to the general meeting, the bylaws, members' dues and the treasurer checking accounts before the meeting.

## 3.97.0 — 2026-11-27

### Improved
- **Raffle guides for schools and fire brigades rewritten**: the "How to run a raffle for your school" and "...for your fire brigade" guides no longer share the structure and sentences of the other audience guides. The school one now covers who decides (the parents' association or school board), the school calendar (parents' meetings, end of term), and stresses, in the body text and not only in a tip, to never put a pupil's name or other personal data on the ticket. The fire brigade one covers the brigade's own board or command, a concrete reason (a vehicle, hoses, protective gear), door-to-door selling in uniform, and the verification QR code to keep the trust of people who buy year after year.

## 3.96.0 — 2026-11-27

### Improved
- **Club and neighbourhood-party guides now have real content**: `/rifas-para-clubes` and `/rifas-para-festas` no longer repeat almost the same text as the other audience guides; they now cover what's specific to each — the club's board and colours, sponsors; the residents' committee or just a group of neighbours, and who holds the money until the draw.

## 3.95.0 — 2026-11-27

### Fixed
- **Homepage title after the page loads**: it showed just "Raffle Generator" instead of the full title the server already sends to visitors without JavaScript; React now restores the right title.
- **Visual shift in the header**: measuring what fits beside the app name could, for an instant, make the header wrap to two lines and push the rest of the page down; the real cause was found (not the ads) and fixed.

### Improved
- **Homepage keeps its explanation and guides after mounting**: "How it works", the tutorial, the video, "About" and the "How to" guides now also live in the page body, not only in the "Help" menu.
- **Languages load in parallel**: fetching the interface texts no longer waits for the language list just to decide the page's language, which speeds up first paint with content on phones and slow connections.
- **"How to run a raffle for your parish" guide with more of its own voice**: deciding with the parish council, the verifiable draw as the answer to buyers' trust, and no more mention of one specific local authority (it varies by region).

## 3.94.0 — 2026-11-26

### Fixed
- **Small text in the design gallery, on mobile**: inside the "No template? Pick one from the gallery" panel, the "How many prizes" list, the date format and the "text before the date" field showed text under 16 px, like the three fields fixed in the previous version. They now show at least 16 px.
- **Step 2 only says "(required)" when it actually is**: when picking a gallery design (which already supplies the digits), step 2's title stops saying "(required)" while the field is filled.

### Improved
- **Homepage description no longer requires Canva**: the description shown in search engines only mentioned the Canva template; it now also says you can pick an existing gallery design instead.

## 3.93.0 — 2026-11-26

### Fixed
- **Small text in three fields on mobile**: the maximum-per-file, number colour and file name fields showed text under 16 px, which makes iOS Safari zoom in on focus. They now match the size of nearby fields.

### Improved
- **"About" now says who makes it**: when the service owner is identified (the same setting used on Terms and Privacy), the "About" page says who created and maintains it, and that the Windows app came first.

## 3.92.0 — 2026-11-26

### Fixed
- **Step 4 (“Destination”) wording on the site**: the tutorial and the homepage said “choose the folder to save the PDFs”, true only for the Windows app — on the site, files download automatically through the browser. The site's wording no longer mentions a folder.

## 3.91.0 — 2026-11-26

### Improved
- **The design gallery now has the same visual weight as uploading the template**: on the homepage, picking an existing design (no Canva needed) is no longer a secondary link tucked below the PDF upload — it now sits in a box with equal prominence.
- **More links between pages**: the draw and price-list guides now link to their own tool (`/sorteio`, `/precario`) instead of the raffle generator, and the homepage now also links to the "How to" guide index (`/como-fazer`).

## 3.90.0 — 2026-11-26

### Fixed
- **Portuguese page no longer silently switches language**: visiting an address with no prefix (`/`, `/tutorial`, the "how to" guides, …) without telling the browser the preferred language is Portuguese — true for many search-engine crawlers and some browsers — used to rewrite the URL and all content to English. The prefix-less address is now always Portuguese, as designed; the 21 prefixed languages keep working as before. `robots.txt` also stops fully blocking the requests the site makes to itself to build the page (`/api/linguas`, `/api/textos`, `/api/guia(s)`) and the public API docs (`/api/v1/docs`), so search engines can render and index the site properly.

### Improved
- **Faster language switcher**: the native language names in the switcher (like "Tiếng Việt" or "Čeština") now use the system font instead of the brand font, so the page no longer has to fetch extra glyphs just to show them — which used to delay the main text and sometimes shift it afterwards.

## 3.89.0 — 2026-11-26

### Improved
- **Three more outline picture libraries in the price list: Tabler Icons, Lucide and Material Symbols** (no credit required): over 100 items gained alternatives from these libraries, picked one by one to truly represent the item (unlike the earlier ones, these can't be matched automatically). Unlike the colour pictures, these take the colour of the current text — on the site, in the Windows app, or on the chosen PDF paper — so they never become invisible on a dark theme or a dark paper.

## 3.88.0 — 2026-11-21

### Improved
- **Two more picture libraries in the price list: Twemoji and OpenMoji**: they join Noto Emoji and Fluent Emoji 3D, without replacing any existing picture — the picker now groups the pictures by library, with each one's name. Twemoji (CC BY 4.0) and OpenMoji (CC BY-SA 4.0) require crediting their authors, which appears in the Privacy policy and, only when one of those pictures is actually used, in the footer of the generated PDF and pickup labels.

## 3.87.0 — 2026-11-21

### Improved
- **More picture choices in the price list, from Microsoft's Fluent Emoji 3D (MIT license, no credit required)**: all 93 catalog items gained, alongside the usual Noto Emoji pictures, a 3D-style alternative wherever one exists for that code — none of the existing pictures were replaced.

## 3.86.0 — 2026-11-21

### Improved
- **Spacing between tickets and crop marks between each one**: turning on crop marks now turns the slack that used to just enlarge the margin into spacing between tickets, and the marks (before only in the sheet margins) now also appear between each ticket.

## 3.85.0 — 2026-11-21

### Fixed
- **Real 404 page**: a wrong link silently showed the generator hidden under the 404 status. Now a real, translated “Page not found” page appears, with a link back.
- **Fallback icon (favicon.ico)**: for old tools that only check that path.

## 3.84.0 — 2026-11-21

### New
- **“Birthday” design in the gallery and the price list**: balloons, bunting and confetti in pink, teal and yellow — the 25th design joining the existing ones, so a birthday party gets its own look on the tickets, the price list and the tokens.

## 3.83.0 — 2026-11-21

### Improved
- **More icon choices per price-list item**: every catalog item can now have up to 8 pictures to choose from (was 5) — all 93 items gained at least one new alternative, picked to fit (water got a wave, coffee a mate drink, cake some confetti…).

## 3.82.0 — 2026-11-20

### Fixed
- **Uneven margins when filling the sheet with fewer tickets than fit**: asking for fewer tickets per sheet than the maximum left them pushed to the top-left, with all the slack at the bottom-right — a straight guillotine cut no longer lined up. They're now always centered, with equal margins on all four sides.

## 3.81.0 — 2026-11-20

### New
- **Pick-up tickets**: pay in one place and pick up in another? On the price list page, each item becomes a ticket with the picture, the name, the price (if you want it) and the zone where it is picked up (the bar, the kitchen…), with the copies you choose, 24 per A4 sheet with cutting guides and one color per zone. A combo gives one ticket per item, each in its own section's zone (site and Windows app; tutorial and videos included).

## 3.80.0 — 2026-11-20

### New
- **Combos across sections in the price list**: join 2 to 4 catalog items, even from different sections (for example, a sandwich and a drink), at a single price. The combo appears in a new section, “Menus and combos”, with the items' pictures side by side, and can have a name of its own (site and Windows app).

## 3.79.0 — 2026-11-20

### New
- **Colors and logo in the price list**: you can change the design's main, accent and paper colors (the prices adjust themselves so they always stay readable) and put your association's logo (PNG or JPG) in the header, on the left or the right, or in the footer (site and Windows app). The colors and the position are kept in the price-list file and in the shared link; the logo is only used to draw the preview and the PDF and is never stored.

## 3.78.0 — 2026-11-20

### New
- **Up to 5 pictures per item**: in the price list, click an item's picture and choose the one you like best out of up to 5 (water can be a drop, a tap, ice, a glass…). Your choice shows in the PDF and is kept in the price-list file and in the shared link (site and Windows app).

## 3.77.0 — 2026-11-20

### Improved
- **Tidier lists and price-list rows**: all the drop-down lists on the site now look like the other fields, with an arrow that follows the theme (light and dark). In the price list, the × that removes an item and the photo button take far less room, the prices no longer jump to a second line and, on a phone, the name sits on top with the fields below.

## 3.76.0 — 2026-11-20

### New
- **Your own photos in the price list**: on each item you can press “Photo” and put your own image (PNG or JPG) in place of the icon (up to 20 per price list; site and Windows app). The photo is reduced on your computer and is only used to draw the preview and the PDF: it is not stored on the server, in the price-list file or in the shared link.

## 3.75.0 — 2026-11-20

### New
- **Share the price list by link** (on the site, when the service has a database): “Share by link” on the price list page creates a link that anyone can open to see and continue your price list (texts, items, prices and design). It is kept for 90 days after its last access, with nothing about who shares it; the Privacy policy was updated.

## 3.74.0 — 2026-11-20

### New
- **Two sizes in your price list**: turn on “Two sizes (two prices per item)” (site and Windows app) to write two prices for each item (for example small and large, or the item and the meal deal). The two columns come out aligned, with the names you choose above them (“Small” and “Large” by default), and are saved in the price-list file.

## 3.73.0 — 2026-11-20

### New
- **Table cards**: in the price list's format choose “Table cards (4 per A4 sheet)” (site and Windows app) and the price list comes out as A6 cards, four on an A4 sheet with dashed cutting guides, ready to print and cut for the tables (up to 12 items).

## 3.72.0 — 2026-11-20

### New
- **“Blackboard” price list**: a new design in the “Occasion and theme” list (and in the Windows app): dark green school-blackboard background, a wooden frame and chalk-style text (white and yellow), ideal for a food stall, a café terrace or a classroom.

## 3.71.0 — 2026-11-20

### New
- **Numbered token vouchers** (in the price list, with a made-up currency; and “Extras → Price list… → Numbered vouchers…” in the Windows app): choose how many tokens each voucher is worth, the title and a note, see the voucher in the price list's design and create them. It continues in the raffle generator, which numbers the vouchers with series, verification QR codes and sheets ready to print.

## 3.70.0 — 2026-11-20

### New
- **Price list generator for events** (`/precario`, and “Extras → Price list…” in the Windows app): pick the occasion (the one for this time of year is suggested) and the items from a catalogue with pictures, type the prices in your country's currency or a made-up one (tokens…) and download the PDF (or an image) ready to print, in A5, A4 or A3 and with the gallery's 24 designs. There is also a new guide: “How to make a price list for an event”.

## 3.69.0 — 2026-11-19

### New
- **Brazilian Portuguese** (`/pt-br`): the site, the guides and the legal pages now also exist in Brazilian Portuguese, with its own vocabulary, a Privacy Policy adapted to Brazil's LGPD, and the language picked automatically when the browser is set to pt-BR. European Portuguese stays as it is, with no prefix in the address.

## 3.68.0 — 2026-11-19

### New
- **Three new guides, by topic** (not by audience): how to number raffle tickets, how to run a verifiable draw (it links to the «Draw» page) and how many tickets to make and at what price. Find them in «All guides» (`/como-fazer`), in 22 languages.

## 3.67.0 — 2026-11-19

### New
- **«How to» guides index** (`/como-fazer`): one page listing every guide with a short summary, and each guide now ends with links to the others. Also in the «Help» menu («All guides»).
- The guides and the index tell Google the path they sit on (Home › How to › guide), so search results can show it.

## 3.66.0 — 2026-11-19

### New
- **Invitation to leave a comment:** after downloading your raffles, a discreet notice appears (once per device) inviting you to leave a comment, anonymous if you like. You can dismiss it with “Not now”.

## 3.65.0 — 2026-11-19

### Improved
- **A lighter and safer site:** if you only generate raffles, you now download 24 % less code (the admin panel, the template editor and the draw page only load when you open them). The site also now sends security headers and answers link checkers and share previews.

## 3.64.0 — 2026-11-19

### New
- **Weekly backup of the admin panel data:** every Monday the service saves, in the same provider's storage as the database, a copy of the history, goals, action log, comments and SEO texts (last 8 weeks), with a script to restore it.

## 3.63.0 — 2026-11-19

### New
- **Real site performance in the statistics:** the admin panel shows, per day, how long the page takes to appear, how much the content moves and how long it takes to respond to a click, measured in visitors' browsers (mobile and desktop). Just three anonymous numbers per visit; the Privacy policy was updated.

## 3.62.0 — 2026-11-19

### New
- **Visit sources in the statistics:** the admin panel now shows where visits come from, in general categories (search, social networks, e-mail, other sites or direct) and by campaign (utm_source), to measure a promotion. The address of the page of origin and the IP are never stored; the Privacy policy was updated.

## 3.61.0 — 2026-11-19

### New
- **Action log in the admin panel:** who did what and when in the panel is kept for 400 days (logins, comments deleted or hidden, API keys, SEO texts, goals), with no visitor data or passwords.

## 3.60.0 — 2026-11-19

### New
- **Daily goals in the admin panel:** the owner sets a per-day target (sessions, generations, numbers generated, downloads…) and sees whether the last day met it, the 7-day average and on how many of those days it was reached; the daily e-mail report has the same section.

## 3.59.0 — 2026-11-19

### New
- **Comment status in the admin panel:** the owner can mark each comment as read, favourite or hidden (a hidden comment disappears from the public page but is not lost), filter by status and see how many are unread.

## 3.58.0 — 2026-11-19

### New
- **Free-hosting quotas in the admin panel:** it shows how many of the 750 monthly Render hours the service has used (with a projection to the end of the month) and how much space the database takes on Neon's free plan, with a warning in the daily e-mail report before the quotas run out.

## 3.57.0 — 2026-11-19

### New
- **Version markers on the admin panel charts:** each daily chart flags the day a new app version arrived (and the daily report says which), so a rise in errors or response time can be tied to the update that caused it.

## 3.56.0 — 2026-11-19

### New
- **Weekly and monthly e-mail summary for the site owner:** on Mondays the week's summary arrives and on the 1st the month's, with totals compared with the previous period and a thumbnail of each day. They read from the permanent history. Counts only.

## 3.55.0 — 2026-11-19

### New
- **Instant e-mail alerts for the site owner:** if there is a run of server errors, engine restarts, memory near the limit or the database not responding, a warning arrives right away (without waiting for the daily report and without repeating for 6 hours). Counts only.

## 3.54.0 — 2026-11-19

### New
- **Permanent history in the admin panel:** a summary of each day is saved after midnight, so the daily evolution now shows months and up to 2 years (before, only 90 days). Counts only, like the rest of the panel.

## 3.53.0 — 2026-11-19

### New
- **Daily e-mail report for the site owner:** every day, just after midnight, an e-mail arrives with everything recorded during the day that just ended (usage, audience, errors and server resources), compared with the average of the previous 7 days, so the app can be followed without opening the admin panel. Counts only: never visitor data.

## 3.52.0 — 2026-11-19

### Improved
- **Comments without an IP address:** instead of the IP, only the country the comment was sent from is stored (only the site owner sees it). The IP address is no longer stored: those of earlier comments were deleted, and the Privacy policy was updated.

## 3.51.0 — 2026-11-19

### New
- **Comments:** a “Comments” page where everyone can see what other people think of the generator, and a page to leave yours: you can stay anonymous or show a name (without a name, “Visitor no. …” appears). Your IP address is kept only for the site owner, to stop abuse, is never shown and is deleted after 90 days.
- **Report a problem:** a new page where you describe a bug and, when you press “Open”, it is created directly on the project's GitHub, no account needed (your IP is not sent and the browser's technical information is only included if you add it).
- Both pages and the “Comments” and “Report a problem” buttons are in plain view in the header, the menu and the footer; the Privacy policy (22 languages) explains what is stored.

## 3.50.0 — 2026-11-18

### Improved
- **A header that adapts to the screen:** all options sit on the right in a single row with no gaps, and as the screen shrinks they move one by one into a “burger” menu (the light/dark mode and the look first, the donation button last). On phones only the app name and the menu button remain; the menu opens with the pages, help, sharing and settings.

## 3.49.0 — 2026-11-18

### New
- **Dashboard with day-by-day evolution:** a new “Daily evolution” view shows, over up to 90 days, everything the server stores in its database (sessions, generations, numbers generated, languages, countries, looks, gallery, editor, API, requests, response times, CPU and memory…), with the trend of each indicator and a CSV download of it all. It is an owner-dashboard feature: visitors will not notice any difference.

## 3.48.0 — 2026-11-18

### Improved
- **“Help” menu in the header:** the tutorial, the video and the “How to” guides now share a single tab, “Help”. The header is shorter and the app name always shows in full on one line, in any language and screen size (it used to be cut off or split in two lines).

## 3.47.0 — 2026-11-15

### Improved
- **Template gallery:** the design list is no longer cut off or misplaced in some themes; each prize has its number; every text box shows its character limit (for example 12/50); and the “Use this template” button no longer sits right against the last box.
- **Draw date in its own calendar:** instead of the browser's field (which showed “dd/mm/yyyy” and a picker in a different language from the site), there is a calendar in all 22 languages, with months and weekdays in the chosen language, the date written the way that language writes it, the right first day of the week and “Today” and “Clear” buttons. It works with the keyboard (arrows, Page Up/Down, Home/End, Enter and Esc).
- **A fuller “About”:** the text was rewritten, in all 22 languages, and explains who the generator is for, what it does, what to do after printing, how it protects privacy and where it can be used.

## 3.46.0 — 2026-11-15

### Improved
- **Donation button easier to see:** when the service has a donation link, the button now appears in the header (next to «Share») and, after generating the files, with a short invitation. It is still in the footer too.

## 3.45.0 — 2026-11-14

### Improved
- **Template gallery on a single line:** the 24 designs are now picked from a one-line box where each option shows a mini drawing of the template, instead of a long list of buttons. It works with the mouse, touch and keyboard (arrows, Home/End, a letter, Enter and Esc).

## 3.44.0 — 2026-11-14

### Improved
- **Privacy:** usage counts now include the visit's country (only the code, deduced by the hosting network; the IP address is still not stored). The Privacy policy explains it in all 22 languages.

## 3.43.1 — 2026-11-14

### Improved
- **Cleaner footer:** the “How to” guides now appear only in the header group; they no longer repeat at the bottom of the page.

## 3.43.0 — 2026-11-14

### Improved
- **Draw date in a calendar:** in the template gallery you pick the date in a calendar and then how it appears on the ticket (31/12/2026, 31 Dec 2026, December 31, 2026 or with the weekday), written in the site's language. You can still type it by hand, now up to 60 characters.
- **Wider text:** text pages (guides, tutorial, terms…) now use the full width of the page, with fewer lines and paragraphs.

## 3.42.0 — 2026-11-14

### Improved
- **Header:** the new “How to” group, next to the tutorial, gathers the guides (schools, associations, clubs, firefighters, neighbourhood parties and parishes). The “Share” button moved from the footer to the header, highlighted, and its list shows the WhatsApp, Telegram, Facebook, e-mail and “Copy link” icons.

## 3.41.0 — 2026-11-14

### Improved
- **Automatic preview:** when you change the template, the digits, the logo or any field that alters the final page (numbers, digits, sheet, series, colours, QR…), the preview with real numbers refreshes by itself, without pressing “Preview”. If something is wrong, the reason shows next to the viewer, with no pop-ups.

## 3.40.0 — 2026-11-14

### New
- **3 to 10 prizes in the gallery:** in all 24 gallery designs you choose how many prizes the ticket has (3 to 10; it used to be 3 at most). From 6 on they go into two columns. Also in the Windows app.

## 3.39.0 — 2026-11-13

### New
- **Windows app 2.7:** the gallery and the template editor now accept extended Latin, Vietnamese, Greek, Cyrillic, Chinese, Japanese and Korean, like the site since 3.37 (Hindi, Arabic and Hebrew are still missing). Download it from the Changelog page.

## 3.38.0 — 2026-11-13

### New
- **“Share” button:** in the footer and, after generating the files, on the delivery card. It opens a short list (your phone's or computer's share sheet, WhatsApp, Telegram, Facebook, e-mail and “Copy link”) to let other associations, schools and festival committees know about the generator. The links carry only the site address in the language you are using: no tracking and nothing stored. It has a tutorial topic and a video.

## 3.37.0 — 2026-11-13

### New
- **More letters in the gallery and the template editor:** texts can now use extended Latin (Polish, Czech, Romanian, Turkish…), **Vietnamese, Greek, Cyrillic (Russian, Ukrainian)**, **Chinese, Japanese and Korean**. Hindi, Arabic and Hebrew are still missing (they need a writing technology the PDF generator lacks) and show a warning instead of a broken image. In the PDFs only the text typed by the user changes; what already came out the same stays the same.

## 3.36.0 — 2026-11-13

### New
- **“How to” guide for parishes:** “For parishes” (link in the footer), with the step-by-step to run a raffle for your parish: patron saint feasts, fairs, repairs, Christmas hampers and catechism. It is in all 22 languages and reminds you to check with your local authority whether the raffle needs a licence.

## 3.35.0 — 2026-11-13

### New
- **Windows app 2.6:** the “Extras” menu gains “Save request…” and “Open request…” (a .rifas file with the numbers, the name, the series, the colours and the crop marks, with no template or paths), the template editor can add images (PNG or JPG) and “View → Visual” goes from 2 to the site's 14 themes (colours only). It also brings what came since 2.4: the editor, the gallery's 24 designs and the 22 languages.

## 3.34.0 — 2026-11-13

### New
- **Three new “How to” guides:** “For clubs”, “For fire brigades” and “For neighbourhood parties” (links in the footer), with the step-by-step to run a raffle in each case. They are in all 22 languages and remind you to check with your local authority whether the raffle needs a licence.

## 3.33.0 — 2026-11-13

### New
- **Public API for batches** (`/api/v1`, with Swagger at `/api/v1/docs`): lets other programs generate several raffle jobs from a single template, with a key, daily quotas and limits. People using the site always go first.
- **Four new languages:** Catalan, Ukrainian, Indonesian and Vietnamese. The site and the Windows app now speak 22 languages, with tutorial, terms, privacy, how-to guides and screenshots.
- **Search-engine texts editable per language:** the owner edits the titles, descriptions and guides of each language in the admin panel, stored in the database, with no new deploy.

## 3.32.0 — 2026-11-13

### New
- **20 new templates in the gallery (24 in total):** Páscoa, Carnaval, Santos Populares, Coração, Praia, Halloween, Magusto, Futebol, Escola, Festival, Solidária, Bombeiros, Retro, Minimalista, Vindima, Arraial, Tesouro, Primavera, Inverno, Cinema. All drawn from scratch for this project, with a stub, on the site and in the Windows app (where the gallery becomes a drop-down list).

## 3.31.0 — 2026-11-13

### New
- **Template editor v2:** undo and redo (Ctrl+Z, Ctrl+Y), duplicate (Ctrl+D), change the drawing order, add your logo (PNG or JPG) and **share the design by link**: it is kept 90 days after its last access, without images and without data about who shares (it only appears when the service has a database). The Privacy Policy says so.
- **Windows app 2.5:** gets the template editor (Extras menu) and moves to Python 3.15.

### Improved
- The Changelog has a link to download the Windows app.

## 3.30.0 — 2026-11-12

### New
- **“How to” pages:** two written guides, “For schools” and “For associations” (links in the footer), with the step-by-step to run a raffle: design the ticket, one series per class or seller, print with cut marks, track sales and hold a verifiable draw. They are in all 18 languages and remind you to check with your local authority whether the raffle needs a licence.

## 3.29.0 — 2026-11-12

### Improved
- **Ads on the sides:** when ads are on (they are not for now), on wide screens they appear on both sides of the content, one on each side, fixed and without moving the page; on other screens there is a single block at the end of the page. They still never appear in the editor, in the generated files or in the Windows app.

## 3.28.0 — 2026-11-12

### New
- **Google ads (prepared, switched off):** the site can show a Google ads block (AdSense) at the end of the home page, the tutorial, “About”, the draw and the changelog. They never appear in the editor, in the generated files, in ticket verification, in the dashboard or in the Windows app, and in the European Economic Area and the United Kingdom only after you choose in Google's consent message. The Privacy Policy says so, in all 18 languages, when ads are on; for now they are off until the owner of the service configures them.

## 3.27.0 — 2026-11-12

### New
- **Template editor:** instead of using a Canva template, design the ticket on the site (the “Template editor” page, linked from step 1): add texts, rectangles, lines and the number 0001 (once, or twice if it has a stub), drag each element into place with the mouse or arrow keys, change colors, sizes and the background, and press “Use this template”. The screen uses the Vera font, the same as the PDF, so what you see is what you get; the draft stays only in the browser. Texts can't contain sequences like 0123, which the program would mistake for the ticket number (the screen and the server warn you).

## 3.26.0 — 2026-11-12

### New
- **Five new themes:** Halloween, Beach, Old newspaper, Green terminal and Circus poster, each with light and dark. The site now has 14 themes; the layout is the same in all of them (only colors and styling change).

## 3.25.0 — 2026-11-08

### New
- **One address per language for search engines:** each language has its own address (/en, /ja/tutorial…) with title, description and text in that language, and the site tells Google which versions are equivalent (hreflang). Portuguese stays at /. The chosen language now shows in the address bar.

## 3.24.1 — 2026-11-08

### Improved
- **Tick boxes aligned:** “One color per series” and the other tick boxes now sit next to their text instead of at the far end of the card.

## 3.24.0 — 2026-11-08

### Improved
- **Tutorial with screenshots of the site:** the basic tutorial topics now show the site itself, in all 18 languages, instead of the Windows app.

## 3.23.0 — 2026-11-08

### New
- **Tutorial and video for every feature:** the tutorial gets one topic per feature (series, list and control sheet, crop marks, gallery, your brand, QR, draw, save and share, install as app, themes), each with a short video recorded in the interface itself, in Portuguese and English.
- **Changelog, Terms, Privacy and Contact in 18 languages:** the text appears in the chosen language. The Changelog has a translated summary of each version (the full one is Portuguese); the legal texts are translations without native review and the Portuguese version prevails in case of difference.
- **Windows app 2.4** with what the site gained since 3.10: an “Extras” menu with series, prefixes and color per series, skipped numbers, number color, logo, crop marks, template gallery, verifiable draw and list (CSV) and control sheet export; plus automatic Christmas look in December. The verification QR and install as app stay on the site only.

## 3.22.0 — 2026-11-08

### Improved
- **Contrast of the 9 themes measured for real:** a browser test measures text against the real background pixels, in light and dark (WCAG AA), and what failed was fixed.
- The large decorative step numbers are no longer read by screen readers.

## 3.21.0 — 2026-11-08

### New
- **Verifiable draw** (“Draw” page): draws numbers from a range (with numbers to skip) so anyone can repeat it and get the same result, using a public seed. It runs in your browser and “Copy link” shares the same draw.
- The method is documented step by step, with a reference implementation that gives the same numbers as the site.

## 3.20.0 — 2026-11-08

### New
- **QR on every ticket:** a verification QR code in a corner of each ticket (single-ticket templates), with corner and size options. Scanning it opens a page confirming this service issued the code for that ticket. It is signed with a server-only key; nothing is stored in a database. It does not prove payment or a win.
- It only appears when the service owner sets the key. Requests with QR are capped at 10,000 numbers.

## 3.19.0 — 2026-11-08

### New
- **Your brand:** the number color (any template; a series color wins) and your association's **logo** on every ticket (PNG or JPG up to 2 MB, single-ticket templates), with corner and size (10 to 40 %). PNG keeps its transparency.
- The logo stays only in the session (erased with it and with “Clear everything”) and shows in the preview.

## 3.18.0 — 2026-11-08

### New
- **Template gallery:** pick one of four designs (Bosque, Quermesse, Natal and Gala), write title, organization, up to three prizes and the date, check the preview and press “Use this template”: template and digits are ready. Each design is a ticket with a stub.
- The designs are original to this project, in the free Vera font. The font only has the Latin alphabet: other letters show a warning.

## 3.17.0 — 2026-11-08

### New
- **Crop marks:** a checkbox in the sheet panel (single-ticket templates) draws short lines in the margins, extending each cutting line. It needs at least 3 mm of margin.
- The **stub** (the number twice on each ticket) already worked: now it is tested and documented.
- The **bleed** is already respected: if the Canva PDF has a TrimBox smaller than the page, the ticket is only what lies inside it.

## 3.16.0 — 2026-11-08

### New
- **Export the ticket list (CSV):** a file for Excel or Calc, one ticket per row (series, number and empty Name, Contact and Paid columns), respecting prefixes, series and skipped numbers.
- **Sales control sheet (PDF):** an A4 table to print and fill in by hand (36 tickets per page, with a “paid” box). In languages whose letters the PDF cannot write, the headings come out in English.
- Nothing is stored on the server: the list comes only from the form.

## 3.15.0 — 2026-11-08

### New
- **Series and prefixes:** text before the digits (A- gives A-0001). With several series separated by commas, each repeats the range and gets its own PDFs. A prefix takes letters, space, dot, hyphen and slash (up to 6 characters, no digits).
- **Skip numbers:** 13, 100-110 removes those numbers from the sequence (summary, files and verification count only what is printed).
- **A color for each series.**
- All of this also goes in “Copy link” and in the preview.

## 3.14.0 — 2026-11-08

### New
- **Install as an app (PWA):** install the site on your phone or computer; the app shell opens even offline (generating still needs the server). A simple service worker only stores the page, the app files and the interface texts, and never touches your files or generation requests.

## 3.13.0 — 2026-11-08

### New
- **Remember the digits file:** whoever comes back next year does not repeat it. It stays only in your browser (never on the server) and is reused with a new template; choosing another replaces it and “Clear everything” erases it.
- **Copy link:** a button that copies a link with the form values (from, to, mode, maximum per file, paper, margin and name). Whoever opens it sees the same values; files never go in the link.

## 3.12.0 — 2026-11-08

### New
- **Terms of use**, **Privacy policy** and **Contact** pages, linked in the footer. They are provisional versions, to be reviewed with legal support before the service charges anything.
- **Donate button** in the footer: it only appears when the owner sets the link. The contact e-mail and the responsible person's name also come from server configuration, never from the code.

## 3.11.0 — 2026-11-08

### New
- **Usage funnel** in the admin panel: how many events there are at each stage (session, template, digits, preview, generation, download) and what share of the previous stage reached the next. It shows where people give up. It counts events, not people.

## 3.10.0 — 2026-11-08

### New
- This page: the **Changelog**, with everything that changes, version by version.
- In **December** the automatic visual theme is **Christmas** (for anyone who never picked one). Choosing another theme is still remembered.

### Improved
- One dependency fewer on the server (`python-multipart` was no longer used: files arrive as a raw body).

## 3.9.0 — 2026-11-08

### New
- Layout designed for **large screens** (4K, ultra-wide) and **recent phones**: compact header and 44 px buttons.
- The preview shows an image when the browser cannot show PDFs inside the page (Chrome on Android).
- The admin panel records the **screen type** (class, size, family) without storing anything personal.
- The service calls itself every 10 minutes so it does not fall asleep.

## 3.8.0 — 2026-11-08

### New
- **Admin panel** (owner only, with a password) with charts and explanations of system and usage: aggregates only, never personal data.

## 3.7.0 — 2026-11-08

### New
- **SEO**: title, description and text per page, `robots.txt`, `sitemap.xml` and a real 404 for pages that do not exist.

## 3.6.0 — 2026-11-08

### Improved
- The site delivers **a single JavaScript file**, obfuscated and pre-compressed: what travels is much smaller than before.

## 3.5.0 — 2026-11-08

### New
- **Matrix Gamer** visual theme: falling green characters and neon glow.

## 3.4.0 — 2026-11-08

### Improved
- Styles move to **Sass** and ship as **a single CSS**. The page structure is the same in every theme: a theme only changes colors and formatting.

## 3.3.0 — 2026-11-07

### New
- **Visual themes**: Premiado (the new default look) and seven more (Quermesse, Arcade, Brutalista, Risografia, Janela 98, Gala and Natal), each with light and dark.
- New app icon.
