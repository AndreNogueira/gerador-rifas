ARTIGOS = {
    "passos": {
        "titulo": "Numbered raffle tickets in four steps",
        "resumo": "A complete guide to the generator: upload a design, choose numbers, print the PDF, track sales and draw a winner, all without an account.",
        "seccoes": [
            {"titulo": "Before you start", "paragrafos": [
                "Running a raffle means three jobs: making the tickets, knowing who holds each number and drawing a winner without arguments. This article follows that order with an example you can copy: a club that needs 1,000 tickets for its summer fair.",
                "You need a computer or a phone with a browser, and no account. Many places require a licence or a registration before a raffle can be sold, and the rules differ between countries, so check with your local authority first.",
                "If you use your own design, prepare two files: the ticket design as a PDF, and a second file with the digits 0 to 9 in the same font. If you have no design at all, the site has {desenhos} ready-made ones.",
            ]},
            {"titulo": "Step 1: the ticket design", "paragrafos": [
                "Open the {criar:ticket generator}. In Canva, or any other design program, type the sample number 0001 on both the stub and the main part of the ticket, then download a PDF. The number has to be real text, not a picture. Only the first page is used.",
                "You can upload a single ticket or a sheet already laid out with 0001, 0002, 0003 and so on. With a single ticket, the generator fills the sheet with as many copies as fit, and shows the fields {t:lay_papel}, {t:lay_margem} and {t:lay_por_folha}. If more than 24 fit, it warns you that they will be small and fiddly to cut.",
                "No design? You have two options in the same step: the gallery of {modelos:ready-made templates} or the {editor}. Both supply the digits for you, so you can skip step 2.",
            ]},
            {"titulo": "Step 2: the digits", "paragrafos": [
                "The generator writes each number in the font of your design, so it needs to see all ten digits. The best option is a PDF containing the text 0123456789 in the same font and weight, because it stays sharp at any size. A PNG or JPG also works, with the digits in one row and a small gap between them. Each file can be up to {upload_mb} MB.",
                "Once both files are uploaded, the site tells you how many tickets it found per page and which sample numbers it read. If it cannot find 0001, go back to your design and make sure the number is text.",
            ]},
            {"titulo": "Step 3: the numbers", "paragrafos": [
                "For our club, type 1 in {t:de} and 1000 in {t:ate}. The {t:algarismos} field sets the width: with 4, the first ticket reads 0001. To sell separate books, type a prefix in {t:web_prefixos}: A- gives A-0001. With A-, B- each series repeats the range and gets its own PDFs. Use {t:web_saltar} to leave numbers out, for example 13, 100-110.",
                "If you plan to use a guillotine, turn on {t:web_marcas}. If you enter a ticket price in {t:web_preco_cada}, the site shows what the raffle brings in if every ticket sells. A thousand tickets at 2 pounds make 2,000 pounds before costs.",
                "There are two ways to receive the result. {t:modo_varios} splits the job into files holding a maximum number of tickets, which has to be a multiple of the tickets per sheet. {t:modo_unico} puts everything in one file.",
            ]},
            {"titulo": "Step 4: generate and print", "paragrafos": [
                "Fill in {t:nome_ficheiros}, which is required. Press {t:previa} to see the first sheet with real numbers and check the font, size and position. Then press {t:gerar}. Every PDF is checked at the end, page by page and number by number.",
                "One file downloads as a PDF. Several files download as a ZIP. The names use what you typed followed by the range, for example “Summer fair - 0001 - 0300.pdf”. In the print dialogue choose “Actual size” or 100%, never “Fit to page”, or the tickets will change size.",
            ]},
            {"titulo": "Keeping track of sales", "paragrafos": [
                "Numbering is only half the work. {t:web_exportar_csv} gives you a file that opens in Excel or Calc, with one row per ticket and empty columns for name, contact and payment. {t:web_folha_controlo} gives you the same thing as a PDF to print and fill in by hand at a stall with no laptop.",
                "{t:web_copiar_ligacao} copies an address holding the numbers and options you chose. It does not carry your design or your digits: whoever opens it has to upload the files. It is handy for passing settings to a colleague.",
            ]},
            {"titulo": "The draw and the other tools", "paragrafos": [
                "After sales close, use the {sorteio:draw page}. Enter the first and last number, leave out the unsold ones and use a public code that nobody controls. Anyone can repeat the calculation and confirm the result.",
                "There are more tools around the raffle: the {calculadora} to set a price, the {cartaz:poster maker} to announce it, the {precario:price list generator} for the food stall and the {calendario:activity calendar}. The site is available in {n_linguas} languages. If you learn better with pictures, follow the {tutorial:step-by-step tutorial}.",
            ]},
            {"titulo": "Checklist for print day", "paragrafos": ["Before sending everything to the printer, spend five minutes on this:"], "lista": [
                "Licence or registration sorted, if one is needed.",
                "Draw date, prizes and a contact visible on the ticket.",
                "Preview checked, with digits in the right font.",
                "One test sheet printed at 100% and measured with a ruler.",
                "CSV list or control sheet downloaded.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Design a raffle ticket with no software",
        "resumo": "No design program? Build your ticket in the site's editor with text, shapes, a stub and the number. Start blank or from a sample, then print.",
        "seccoes": [
            {"titulo": "When the editor is the right choice", "paragrafos": [
                "The {editor} is for people who need a ticket in a few days and do not want to learn a design program. You work in the browser with a mouse or a finger, and the result goes straight into the generator as your design.",
                "If you already have a Canva design you like, you do not need the editor: export it as a PDF and upload it. If you only want to type a title and prizes into a finished layout, the {modelos:ready-made templates} are quicker. The editor sits between the two: you put each thing where you want it, with nothing to install.",
            ]},
            {"titulo": "Start blank or from a sample", "paragrafos": [
                "{t:web_editor_modelo} places a complete ticket on screen: organisation and venue, title, two prizes, the draw date, the number in position and a stub for the seller. The wording is there to be replaced. For most raffles it is easier to change this than to begin with nothing.",
                "If you prefer a blank canvas, there are only a few building blocks, and they are enough:",
            ], "lista": [
                "{t:web_editor_texto}, with size, colour, bold and alignment.",
                "{t:web_editor_retangulo}, for frames and bands of colour.",
                "{t:web_editor_linha}, for example to mark where the stub tears off.",
                "{t:web_editor_numero}, the sample number the generator will replace.",
                "{t:web_editor_imagem}, for a logo, as PNG or JPG up to 1 MB.",
            ]},
            {"titulo": "The number and the stub", "paragrafos": [
                "One rule matters here. The number 0001 appears once, or twice if the ticket has a stub. With a stub, the same number is printed on both sides: one stays with the seller and the other goes to the buyer. On draw day this is what settles questions.",
                "Your other text must not contain runs such as 0123, because the generator would mistake them for the ticket number. Dates are fine. In a phone number, a separate group starting with zero, such as the 000 in “912 000 123”, is rejected: type the number without spaces.",
            ]},
            {"titulo": "Arranging the pieces", "paragrafos": [
                "Drag each element into place. If something is hidden behind a rectangle, use {t:web_editor_frente}. To repeat a prize line, press {t:web_editor_duplicar} and change only the words. If you slip, there are {t:web_editor_desfazer} and {t:web_editor_refazer}. You can also choose the background colour, turn text by 90 degrees, which helps on a narrow stub, and change the ticket size.",
                "A practical tip: few colours and large type. A raffle ticket is read in the hand, often in a hurry. Make the main prize stand out, keep the date easy to find and leave space around the number.",
            ]},
            {"titulo": "Handing over to the generator", "paragrafos": [
                "When you are happy, press {t:web_galeria_usar}. The layout becomes your ticket design, the digits are ready, and all that is left is to {criar:choose the numbers}. From there it works like any other raffle: range, optional prefix, crop marks, preview and PDF.",
                "Say a class wants 200 tickets. You design one with a stub, choose 1 to 200, check the sheet in the preview and generate. If 5 tickets fit on a sheet you print 40 sheets. If 8 fit, you print 25.",
                "Before printing the whole run, print the first sheet at 100%, cut out one ticket and check that the size feels right and the small text can be read. That is the moment to go back to the editor, not after cutting all 40.",
            ]},
            {"titulo": "What to put on a ticket", "paragrafos": [
                "The editor does not force anything on you, so keep a list beside you while you design. On the buyer's part, include who is organising, the raffle title, the price, the prizes, the date, time and place of the draw, and the number. If you have a licence number, print it too; ask whoever issues it what the ticket must show.",
                "On the stub, what matters is the number and room to write the buyer's name and contact by hand. Draw two long lines for that. Keep a margin between the text and the edge, so that a slightly crooked cut does not take letters with it.",
            ]},
            {"titulo": "Saving the design for later", "paragrafos": [
                "Where the service allows it, {t:web_editor_partilhar} copies a link to your design. It is kept for 90 days, without the images, and anyone with the link can open it, so do not put personal details in it. It is a good way to ask a colleague to proofread.",
                "If the print run is large, read the {graficas:guide to print shops} too: a few checks on margins and cutting can save a reprint.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Raffle ticket templates, no Canva needed",
        "resumo": "Pick one of {desenhos} raffle ticket designs with a stub, type your title, prizes and date, and get a numbered PDF ready to print. No Canva needed.",
        "seccoes": [
            {"titulo": "A finished design with nothing to export", "paragrafos": [
                "Making a ticket from nothing takes time, and getting the stub right takes longer. So the generator includes {desenhos} original designs, each with a stub and the number already in place. You need no Canva, no exported PDF and no digits file: the gallery takes care of it.",
                "There are designs for Christmas, Easter, Carnival, summer fairs, chestnut and harvest festivals, others for schools, fire brigades and football, and some more neutral ones such as Gala or Minimalista. You can see them all on the {modelos:raffle ticket templates page}.",
            ]},
            {"titulo": "Open the gallery and choose", "paragrafos": [
                "In the {criar:ticket generator}, press {t:web_galeria}. Browse the designs and pick the one that suits the occasion. Think about your printer too: light backgrounds use less ink, and if you print in black and white a high-contrast design holds up better.",
            ]},
            {"titulo": "Fill in your details", "paragrafos": ["Each design asks for only a few things:"], "lista": [
                "{t:web_galeria_titulo}: for example, “Christmas raffle”.",
                "{t:web_galeria_organizacao}: the club, class or parish.",
                "{t:web_galeria_premios}: from 3 to 10 boxes, depending on {t:web_galeria_n_premios}.",
                "{t:web_galeria_data}: picked from the calendar or typed by hand.",
                "The ticket price and the licence number, if you want them printed.",
            ]},
            {"titulo": "Date, prizes and lettering", "paragrafos": [
                "The date can appear in your language's format, with a few words in front such as “Draw on”. All prizes share one type size, which shrinks when there are many or long ones, so keep them short: “Christmas hamper” reads better than a full sentence. You can write in the Latin, Greek or Cyrillic alphabets, and also in Chinese, Japanese or Korean. Hindi, Arabic and Hebrew bring up a warning, because the designs do not have those letters.",
                "The licence number is optional and printed small. The site does not check it: ask whoever issues the licence what your ticket has to carry.",
            ]},
            {"titulo": "How many tickets per sheet", "paragrafos": [
                "{t:web_galeria_tamanho} offers three choices. With 5 per A4 sheet each ticket is about 189 by 54 mm, comfortable for writing a name and phone number on the ticket. With 8 they are close to 98 by 70 mm and with 10 close to 98 by 56 mm, which saves paper.",
                "For 500 tickets that means 100 sheets at 5 per sheet, 63 sheets at 8 and 50 sheets at 10. For a small raffle the difference hardly matters; for a large one it is worth a thought.",
                "One detail if you choose 8 per sheet: the maximum number per file must be a multiple of 8, and the usual value, 300, is not. The site warns you and suggests 296.",
            ]},
            {"titulo": "From design to PDF", "paragrafos": [
                "Check the preview and, when it is right, press {t:web_galeria_usar}. The design becomes your ticket, exactly as if you had uploaded your own PDF. Then choose {t:de} and {t:ate}, a prefix if you sell in separate books, {t:web_marcas} if you will cut by hand, a file name, and press {t:gerar}.",
                "If you leave the text fields empty, the site asks whether to use the sample wording. Read that question carefully: nobody wants 500 printed tickets with made-up prizes.",
                "Print at “Actual size” or 100%. For tickets that will live in pockets, 160 gsm paper holds up better than ordinary paper; check what your printer accepts.",
            ]},
            {"titulo": "An example from start to finish", "paragrafos": [
                "A street party committee wants to sell 400 tickets at 1 pound, with a hamper, a ham and a bottle of wine as prizes. They open the gallery, choose Arraial, type the title and committee name, the three prizes, the date of the last night and the price. They keep 5 tickets per sheet.",
                "After using the design they ask for numbers 1 to 400, switch on crop marks and name the files “Arraial”. They get 80 sheets in two PDFs, the first with 300 numbers and the second with 100, in a ZIP. They print, cut one sheet at a time and hand each seller a book of 20, noting on the control sheet who has which.",
            ]},
            {"titulo": "If the gallery is not enough", "paragrafos": [
                "With the ready-made designs you can change the wording and the number colour and add a logo, but you cannot move the pieces. If you need that, use the {editor} to build your own, or design it in your favourite program and upload the PDF.",
                "Once the tickets are done, a {cartaz:poster} with the same prizes and date will help sell them.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Numbering 5,000 raffle tickets without the copying",
        "resumo": "How to number 5,000 raffle tickets or more: separate files, sheet counts, series for sellers, cutting, sales tracking and using a print shop.",
        "seccoes": [
            {"titulo": "The trouble with large raffles", "paragrafos": [
                "With fifty tickets you can still write the numbers by hand. With 5,000, duplicating pages in a design program and editing them one by one takes hours, and one lapse gives you two identical tickets. Two owners for one number on draw day is about the worst thing that can happen.",
                "The generator works the other way round: the ticket is drawn once and each number is written into place. It takes up to {max_numeros} numbers per request.",
            ]},
            {"titulo": "Setting up the job", "paragrafos": [
                "In the {criar:ticket generator}, upload your design as a PDF and your digits file, or pick a gallery design. Then type 1 in {t:de} and 5000 in {t:ate}. Check {t:algarismos}: with 4, the first ticket reads 0001 and the last 5000. If you want five digits on every ticket, type 5.",
                "Before you generate, the summary under the fields says how many numbers, how many PDFs and how many sheets you will get. That is the place to catch an extra zero.",
            ]},
            {"titulo": "How many sheets", "paragrafos": ["The sheet count depends on how many tickets fit on each. For 5,000 tickets:"], "lista": [
                "5 per sheet: 1,000 sheets.",
                "8 per sheet: 625 sheets.",
                "10 per sheet: 500 sheets.",
            ]},
            {"titulo": "Why you get several PDFs", "paragrafos": [
                "By default {t:modo_varios} is selected, with at most 300 numbers per file. With 5,000 tickets at 5 per sheet you get 17 files: sixteen with 300 numbers and a last one with the final 200, from 4801 to 5000. Numbering carries on from one file to the next, and the lot downloads as a ZIP.",
                "Smaller files are useful: hand one to each volunteer, reprint only the one that jammed, and open any of them without waiting. If your print shop prefers one document, choose {t:modo_unico}. The maximum per file must be a multiple of the tickets per sheet; if it is not, the site says so and suggests a value.",
                "As for time: in our own measurements on the current hosting, 5,000 numbers were ready in about ten seconds. It can take longer, because the server runs one job at a time and somebody may be ahead of you.",
            ]},
            {"titulo": "Series for several sellers", "paragrafos": [
                "In {t:web_prefixos}, type for example A-, B-, C-. Each series repeats the range and has its own PDFs: A-0001, B-0001, C-0001. Mind the arithmetic: three series from 1 to 1000 are 3,000 tickets. A prefix may use letters, spaces, full stops, hyphens and slashes, up to 6 characters, with no digits.",
                "If you would rather have one continuous numbering, leave the prefix out and hand out ranges: 1 to 100 to one person, 101 to 200 to the next. It makes the draw simpler.",
            ]},
            {"titulo": "Cutting without shuffling", "paragrafos": [
                "Turn on {t:web_marcas} if your design is a single ticket: the generator spaces the tickets apart and draws short lines in the margins for the guillotine. It needs a margin of at least 3 mm.",
                "Numbers follow the reading order of each sheet: the first holds 0001 to 0005, the second 0006 to 0010. If you cut a whole stack at once, each pile will count in fives. For consecutive books, cut one sheet at a time, or allow time to put the piles back in order.",
            ]},
            {"titulo": "One test sheet saves a ream", "paragrafos": [
                "Before printing hundreds of sheets, print the first and the last. Measure a ticket, cut it out, read the number on both the stub and the main part and check that the printer has not clipped anything near the edge. Confirm too that the last file ends on the number you asked for.",
                "Keep the ZIP until the draw. If a bundle gets wet or lost, you reprint only the file for that range, without generating everything again or creating duplicate numbers.",
            ]},
            {"titulo": "Tracking sales and using a print shop", "paragrafos": [
                "Download the list with {t:web_exportar_csv} and the {t:web_folha_controlo}, which holds 36 tickets per page. Series and skipped numbers carry through to both.",
                "For a print shop, {t:web_ficha_descarregar} makes an order summary to fill in and send with the PDFs. The numbering is already included, so tell them not to number again. Ask for a proof and confirm that they print at 100%.",
                "If you produce many sets from your own program, there is a {api:public API}.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Your club's logo and colours on every ticket",
        "resumo": "Put a logo on each raffle ticket, change the number colour and tell series apart by colour. Works with Canva, gallery and editor designs.",
        "seccoes": [
            {"titulo": "Why it is worth doing", "paragrafos": [
                "In a small town there may be three raffles going round in the same week. A ticket with the club badge and the home colours is recognised before anyone reads the number, and buyers trust it more.",
                "You do not have to redo your design. The generator lays the colour and the logo over the ticket you already have, without moving the numbers. The design can come from Canva, from the gallery or from the {editor}.",
            ]},
            {"titulo": "The number colour", "paragrafos": [
                "In the numbers step there is a {t:web_cor_numeros} field. Choose a colour and every number prints in it instead of the original. It works with any design, including sheets already laid out.",
                "Pick a dark shade. Yellow or pale orange on white is hard to read, especially at an evening event. If your club colour is light, use it in the artwork and keep the numbers dark.",
            ]},
            {"titulo": "The logo", "paragrafos": [
                "The {t:web_logotipo} field appears when your design is a single ticket repeated across the sheet. That covers the gallery designs, the editor and many Canva files. It accepts PNG or JPG up to 2 MB, and PNG keeps transparency, so a badge without a background looks better.",
                "Under {t:web_logo_posicao}, the {t:web_precario_auto} option looks for a spot where the badge does not cover the number; you can also pick a corner. Set the size under {t:web_logo_tamanho}, between 10% and 40% of the ticket height. The logo prints on every ticket, not just the first.",
                "If your PDF already has several tickets per page, the field does not appear. In that case add the badge to the design before exporting, or export a single ticket and let the generator build the sheet.",
            ]},
            {"titulo": "A colour for each series", "paragrafos": [
                "If you sell separate books, type prefixes in {t:web_prefixos}, for example A-, B-, and turn on {t:web_cor_serie}. Each series gets its own colour for prefix and digits, and that colour takes priority over the number colour.",
                "This helps to separate adult and child tickets, two sections of a club or two draws on the same day. Whoever is on the stall can see at once which series a stub belongs to.",
            ]},
            {"titulo": "Look before you print", "paragrafos": [
                "Press {t:previa} after each change. Make sure the badge does not cover the number, the price or the date. If it covers a number, the site warns you; move it to another corner or make it smaller. A small image stretched up looks blurred on paper, so use the original file rather than a screenshot from social media. One printed test sheet shows both the colour and the sharpness.",
                "If you will print in black and white, picture the result: two different colours can turn into the same grey. In that case rely on the prefix, not the colour, to tell series apart.",
            ]},
            {"titulo": "Three examples", "paragrafos": [
                "A football club in blue shirts picks a light gallery design, dark blue numbers and the badge in the top right corner. That is 800 tickets, 160 sheets at 5 per sheet, all with the same look.",
                "A school sells tickets for its fair and for the leavers' trip. It uses one design, prefixes F- and P-, a colour for each series and the parents' association logo. Nobody mixes up the books on the stall, and each pot of money is counted separately.",
                "A parish already has a Canva design showing the church window. They change nothing in the artwork: they simply pick a dark red for the numbers, matching the title, and generate.",
            ]},
            {"titulo": "What is kept", "paragrafos": [
                "The logo is used to generate your files and follows the same rules as your other uploads: it leaves the server when you press {t:limpar} or after {min} minutes without activity. A copied link carries the colour you chose, never the logo.",
                "There is also an optional box, {t:web_assinatura}, which is off by default. If you want a ticket showing only your club's name, leave it that way.",
                "To announce the raffle with the same look, make a {cartaz:poster} and use the badge there too. Then {criar:generate your tickets}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "What should a raffle ticket cost? Do the sums",
        "resumo": "Work out revenue, profit and the tickets you must sell to cover costs before printing, with worked examples and a margin for unsold tickets.",
        "seccoes": [
            {"titulo": "The question people skip", "paragrafos": [
                "Someone picks a prize, says “let's charge 2 pounds” and the tickets get printed. Only at the end does it turn out that almost all of them had to sell just to pay for the prize. The {calculadora:raffle calculator} answers first: how many you must sell to avoid losing money, and how much is left if things go well.",
                "Everything is calculated in your browser. None of these figures is sent to the server, and you can choose the currency.",
            ]},
            {"titulo": "What to fill in", "paragrafos": ["There are five fields:"], "lista": [
                "{t:web_calc_custo_premios}: what you will pay for prizes. Donated prizes count as zero.",
                "{t:web_calc_outros_custos}: printing, paper, licence, stall hire.",
                "{t:web_calc_preco_bilhete}: the price you have in mind.",
                "{t:web_calc_n_bilhetes}: how many you will put on sale.",
                "{t:web_calc_percentagem}: the share you expect to sell.",
            ]},
            {"titulo": "A worked example", "paragrafos": [
                "A club spends 250 pounds on prizes and 50 on printing and the licence. It plans 500 tickets at 2 pounds. Costs are 300. If everything sells, revenue is 1,000 and profit 700. Just 150 tickets cover the costs.",
                "Now the cautious version. At 70% sold that is 350 tickets, 700 pounds of revenue and 400 of profit. Use this figure when you promise something, such as new kit or a trip. Anything above it is a bonus.",
            ]},
            {"titulo": "When the sums do not work", "paragrafos": [
                "Another idea: 600 pounds of prizes, 50 of other costs and 500 tickets at 1 pound. Selling out brings in 500 and costs 650. The calculator warns you that this loses money instead of leaving a negative number for you to spot. Covering the costs would take 650 tickets, more than exist.",
                "There are three ways out: raise the price to 2 pounds (325 tickets are then enough), spend less on prizes or ask local shops to donate them. Try each; the results change as you type.",
            ]},
            {"titulo": "Choosing the price", "paragrafos": [
                "The right price is what people in that place will pay without much thought. One pound sells quickly but needs a lot of buyers. Five pounds calls for a prize people can see the value of. Think about change as well: round prices avoid muddles on a stall.",
                "For the number of tickets, count sellers and time. Ten people selling 40 each makes 400, not 2,000. Printing too many costs paper and leaves more unsold numbers to exclude from the draw.",
            ]},
            {"titulo": "The costs people forget", "paragrafos": [
                "Sums usually go wrong on the low side. Besides the prizes, think of paper and ink or the print shop's bill, the licence or registration where required, and any payment fees. Add them all into {t:web_calc_outros_custos}.",
                "A donated prize costs nothing, but agree who delivers it and by when. If the gift falls through, the club has to buy it, so run a second calculation with that amount included.",
                "Compare a few scenarios before deciding. With the 300 pounds of costs from the example, 500 tickets at 1 pound sold at 70% leave 50. At 2 pounds and the same share they leave 400. If you think only half will sell at 2 pounds, you still keep 200, four times as much.",
            ]},
            {"titulo": "Afterwards: check the cash", "paragrafos": [
                "On the same page, the {t:web_reconciliar_titulo} section compares the money handed in with what you expect. Enter the price, how many tickets the seller sold and what they gave you. If they sold 40 at 2 pounds, you expect 80; if they hand in 76, 4 are missing.",
                "Doing this seller by seller, as they hand in, saves hunting for the difference at the end when nobody remembers.",
            ]},
            {"titulo": "From the calculator to the tickets", "paragrafos": [
                "When the figures make sense, the button to create tickets takes you to the {criar:generator} with the range ready. There, if you fill in {t:web_preco_cada}, you see again what the raffle brings in.",
                "The calculator ignores tax and does not know your local rules. For a large raffle, talk to whoever does your club's accounts and check the licence.",
                "Keep the figures you used with the minutes or the accounts. Next year you will know what you spent, how many tickets went on sale and how many actually sold, and the percentage stops being a guess. If the first year sold 310 of 500, start the second with 60%.",
            ]},
        ],
    },
    "qr": {
        "titulo": "A verification QR code on every raffle ticket",
        "resumo": "What the generator's QR code confirms when scanned, what it does not confirm, how to switch it on and how to avoid rows at the door and the draw.",
        "seccoes": [
            {"titulo": "What it is", "paragrafos": [
                "The generator can put a QR code in a corner of each ticket. Every code is different and signed: it combines the raffle, the series and the number. Scanning it with a phone camera opens a simple page showing which raffle and which number it belongs to, and whether the code is valid.",
                "If someone makes up a number or alters what the code contains, the signature no longer matches and the page says the code is invalid or has been altered. No app or special equipment is needed.",
            ]},
            {"titulo": "What it does not confirm", "paragrafos": [
                "Be clear about this with everyone. The page does not say that a ticket was paid for or that it won: that remains with the organiser. A ticket copied or remade by someone else shows the same code, so the QR code alone cannot settle who is right.",
                "When in doubt, the stub and your sales record decide: who took that number, when they paid and to whom. The QR code helps to confirm the details on a ticket; it does not replace that record.",
            ]},
            {"titulo": "How to switch it on", "paragrafos": [
                "In the {criar:ticket generator}, choose your design and numbers as usual. If the design is a single ticket repeated on the sheet, the {t:web_qr} box appears among the options. Tick it. Under {t:web_qr_posicao}, the {t:web_precario_auto} option keeps clear of the numbers; you can also pick a corner and change {t:web_qr_tamanho}. Always check the preview, so the code covers nothing important.",
                "It has its own limit: up to {max_qr} numbers per request with QR codes, fewer than the {max_numeros} allowed without. If the box does not appear, either your design already has several tickets per page or the option is not enabled on the service.",
            ]},
            {"titulo": "The raffle identifier", "paragrafos": [
                "When you tick the box, {t:web_qr_id} is filled with eight characters. It is shown on the page the code opens and tells your raffle apart from others with the same name: there are plenty of Christmas raffles.",
                "Publish it on your poster or social pages so buyers can compare. A match only shows that the raffle is the same, not that the ticket is genuine. Keep it for yourself too: reprinting the same raffle means using the same identifier.",
            ]},
            {"titulo": "Test before printing everything", "paragrafos": [
                "Print one sheet at 100% and scan two or three codes with different phones. If they are slow to read, make the code larger or move it to a pale area. Glossy paper and poor light make scanning harder.",
                "Check that the number on the page matches the one printed on the ticket. It takes a minute and catches, for instance, an old sheet mixed in with new ones.",
            ]},
            {"titulo": "Using it on the day", "paragrafos": [
                "At a busy door, scan the tickets that raise a question, not all of them. Compare three things: the raffle name, the identifier and the number. Then look the number up on your control sheet.",
                "When handing over a prize, ask for the ticket, check the matching stub and only then the QR code. For the draw itself there is the {sorteio:draw page}. If two tickets turn up with the same number, go by the sales record, not by who shows the code first.",
            ]},
            {"titulo": "Reprinting without muddle", "paragrafos": [
                "Sometimes a book goes missing or the printer spoils a sheet. Generate only the missing range again, with the same file name, prefixes and identifier, so the page behind the code says the same as on tickets already handed out.",
                "Destroy the spoiled sheets. Two identical tickets in circulation are exactly the argument you wanted to avoid, with or without a QR code.",
            ]},
            {"titulo": "Do you actually need it?", "paragrafos": [
                "For a class raffle of 100 tickets sold to classmates and family, the stub is plenty. A QR code earns its place when tickets pass through many hands, are sold to strangers or carry a valuable prize, and when someone is checking them at the door.",
                "If you use it, tell your sellers what it does and what it does not. One sentence is enough: it confirms the ticket's details, not the payment. That way nobody promises a buyer more than that.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "A raffle draw anyone can check for themselves",
        "resumo": "How to draw raffle numbers in a repeatable way: a public code from drand, leaving out unsold numbers, several prizes and a link to check it.",
        "seccoes": [
            {"titulo": "Why people get suspicious", "paragrafos": [
                "Someone pulls a slip from a bag, the treasurer's cousin wins, and not everyone believes it. Even when everything was honest, people who were not there have no way of knowing. The answer is not to ask for trust: it is to run a draw that can be repeated.",
                "The {sorteio:draw page} works like that. The result depends on four things only: the number range, the numbers left out, how many you draw and a public draw code. The same inputs always give the same numbers on any phone. The calculation happens in your browser.",
            ]},
            {"titulo": "The public draw code", "paragrafos": [
                "Whoever picked the code freely could try several until the result suited them. So the code should only be known after sales close, and nobody should be able to control it.",
                "Our suggestion is drand, a public source of random numbers that publishes a new value at regular intervals. {t:web_sorteio_drand} fills in something beginning with “drand:”, followed by the round number and its value. Using that button connects your browser to an outside service, which receives your IP address.",
                "What matters is announcing it in advance: “the draw uses drand on Saturday at 9pm, after sales close”. If you type a code by hand, it has to be something nobody controls.",
            ]},
            {"titulo": "Step by step", "paragrafos": ["In this example numbers 1 to 500 went on sale, a few did not sell, and there are three prizes."], "lista": [
                "Type 1 in {t:de} and 500 in {t:ate}.",
                "In {t:web_sorteio_quantos}, type 3.",
                "In {t:web_saltar}, type the unsold ones, for example 13, 100-110.",
                "Show that list to entrants before getting the code.",
                "At the announced time, press {t:web_sorteio_drand}.",
                "Press {t:web_sorteio_sortear} and read the numbers in the order they come out.",
            ]},
            {"titulo": "One prize at a time", "paragrafos": [
                "If you want some suspense and draw each prize at a different moment, tick {t:web_sorteio_premios}. Each prize then has its own code and can be checked separately. {t:web_sorteio_ler_voz} reads the number out, which helps in a noisy hall.",
                "If your raffle has series, such as A- and B-, agree beforehand whether each gets its own draw. The page draws numbers, not letters.",
            ]},
            {"titulo": "A sample announcement", "paragrafos": [
                "Put something like this on your poster and social pages: “Sales close Saturday at 8pm. Draw at 9pm in the clubhouse, using the drand code taken at that moment. Unsold numbers are left out and the list is posted beforehand.” Everything is agreed before there is a winner, and that is what gives the result its weight.",
            ]},
            {"titulo": "What this draw does not do", "paragrafos": [
                "A web page that draws numbers gives a raffle no legal standing and replaces no licence. In many places a licence is needed, and the body that grants it may require a different method or independent witnesses. Agree the method with them before selling.",
                "Nor does it know who bought what. Numbers go in, numbers come out. The list of who paid is still yours, on the control sheet or in the CSV file. Before handing over a prize, match the stub to the number.",
            ]},
            {"titulo": "Sharing and checking", "paragrafos": [
                "After the draw, share the link with {t:web_sorteio_partilhar}. Whoever opens it sees the same inputs and the same result, even if they missed the event. Publish the range, the list of left-out numbers and the code as well.",
                "Anyone who wants to go further can confirm that round's value with drand and redo the calculation using the method described on the page, without relying on this site.",
                "For the ceremony you can also download a {t:web_cartao_titulo}, showing the prize and the winning number.",
            ]},
            {"titulo": "What to say in the room", "paragrafos": [
                "Explain the draw in three sentences before pressing the button: these are the numbers sold, the code comes from a source none of the organisers controls, and anybody can repeat the draw at home with the link. Then project the screen or show your phone to the people nearby.",
                "Do not redraw because the winner is absent. What came out stands. Write in the rules, before selling, what happens to an unclaimed prize and how long there is to collect it. No tickets yet? {criar:Create them here}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "A raffle generator with no account: what is kept",
        "resumo": "No sign-up and no password. See what happens to your design, your PDFs and what stays in your browser, and how to clear it all when you finish.",
        "seccoes": [
            {"titulo": "No sign-up", "paragrafos": [
                "Making raffle tickets should not require handing over an email address. The generator has no accounts and no passwords: open the page, upload your files, choose the numbers and download. A school, a club or a print shop all use it the same way.",
                "Having no account has a consequence worth knowing: the site holds no archive for you. The PDF you downloaded is your copy. Keep it.",
            ]},
            {"titulo": "What happens to your files", "paragrafos": [
                "Your design and digits go into a temporary session on the server, because that is where the PDFs are made. They are deleted after {min} minutes without activity, or as soon as you press {t:limpar}. The site warns you when the session is close to expiring and lets you carry on.",
                "If you close the page by mistake and return shortly afterwards in the same browser, the session can be picked up again. After the time limit, upload the files once more.",
            ]},
            {"titulo": "Clear all", "paragrafos": [
                "{t:limpar} deletes your design, digits and generated files and resets the fields. It also removes the copy of the digits kept in your browser. Use it on a shared computer, such as one at a library, a school or a club office.",
                "Download your PDFs first. Once cleared, they cannot be recovered.",
            ]},
            {"titulo": "What stays in your browser", "paragrafos": [
                "To save you repeating yourself, the browser remembers your language, theme and last form values, and may keep the digits file. None of it goes into an account.",
                "If you press {t:web_guardados_guardar}, your design, digits and options are stored under a name in {t:web_guardados_titulo}, in that browser only. To move to another device you can ask for a code: only the name and options travel, never files, and the code lasts 90 days.",
                "Two kinds of link also hold something. {t:web_copiar_ligacao} puts the numbers and options into the address itself. Sharing a design from the {editor}, where available, keeps it for 90 days without images.",
            ]},
            {"titulo": "What the site counts", "paragrafos": [
                "To learn whether the service is used, it records counts: visits, generations, downloads, language, theme, screen type and country code. The policy says that IP addresses, file names and file contents are not stored. The IP address is used in memory for a moment to limit requests and curb abuse, and the hosting provider may record it in its technical logs.",
                "The {privacidade:privacy policy} is the text that counts. Read it, especially if you represent a school or a body with its own data rules.",
                "In these blog articles the video image comes from this site. The YouTube player only opens after you click it, and from then on your browser talks to YouTube.",
            ]},
            {"titulo": "Working as a team", "paragrafos": [
                "Without accounts, you share by sharing files. Whoever prepares the raffle sends the PDF to whoever prints it, and the CSV list to whoever records sales. For someone else to redo the job, send them the design, the digits file and the copied link, which carries the numbers and options.",
                "Each browser tab has its own session, so you can prepare two different raffles side by side without one replacing the other.",
            ]},
            {"titulo": "The limits", "paragrafos": [
                "Free and account-free does not mean unlimited. Each file can be up to {upload_mb} MB, each request up to {max_numeros} numbers, there is a cap on requests per minute and the server runs one job at a time. For a normal raffle you will hardly notice.",
                "If buyers' details worry you, note that the generator does not ask for them. The list of names and contacts is yours, in the CSV file or on paper. Look after it, collect only what you need and destroy it when it is no longer needed.",
                "When you are ready, {criar:start here}. If you have questions, see the {faq:frequently asked questions}.",
            ]},
            {"titulo": "A routine for a shared computer", "paragrafos": [
                "In a club office the same computer serves several people. A short routine stops one person's work showing up for the next:"
            ], "lista": [
                "Generate the PDFs and download the ZIP.",
                "Copy the files to a memory stick or send them to whoever will print.",
                "Press {t:limpar}.",
                "Delete the ZIP from the downloads folder, which belongs to the computer and not the site.",
            ]},
        ],
    },
}
