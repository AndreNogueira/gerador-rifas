"""Terms, privacy and contact in English: a translation of `pt.py` (same pages, sections, paragraphs and {placeholders}). No native review; the Portuguese prevails."""
FRASES = {
    "responsavel_com": "The service is run by {nome}.",
    "responsavel_sem": "The service is run by its author, the person who makes it available online.",
    "contacto_com": "You can contact us at {email}.",
    "contacto_sem": "There is no public contact at the moment.",
    "contacto_pagina_com": "For questions, errors or suggestions, write to {email}. Do you represent an association, a town council or a print shop? Write to us too.",
    "contacto_pagina_sem": "There is no public contact at the moment. You can leave a comment on the site; comments are public, so do not write contact details there.",
    "atualizado": "January 1, 2027",
}

AVISO = ("Provisional version, to be reviewed with legal support. If anything here differs from what the service does, please ask us to correct it. "
         "This is a translation without native review: if the versions differ, the Portuguese one prevails.")

TEXTOS = {
    "termos": {
        "titulo": "Terms of use",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "What this service is",
             "paragrafos": ["The Raffle Generator creates numbered tickets and other materials for parties and fundraisers, such as price lists, vouchers, labels, posters and calendars. It also has a page for drawing numbers. It does not sell tickets, does not receive the raffle money and does not keep lists of participants. The draw has no legal value on its own.",
                            "{responsavel}"]},
            {"titulo": "Whoever organizes the raffle is responsible for it",
             "paragrafos": ["Raffles, tombolas and draws are subject to legal rules (for example, licenses from the town council and rules for associations) that vary "
                            "from case to case. Whoever organizes the raffle is solely responsible for obeying the law, for collecting payments and for handing over "
                            "the prizes. This service does not give legal advice."]},
            {"titulo": "Permitted use",
             "paragrafos": ["The service is free and for reasonable use. It may not be used to produce tickets for frauds or to overload the server: there are limits on file "
                            "size, on numbers per request ({max_numeros}) and on requests per minute, and only one generation at a time."]},
            {"titulo": "Your files",
             "paragrafos": ["The template and the digits are used only to generate your tickets and are deleted from the server after {validade} minutes without activity, "
                            "or when you press “Clear everything”. We use them for nothing else. They remain yours: you only need the right to use what you upload "
                            "(images, fonts, logos)."]},
            {"titulo": "No warranties",
             "paragrafos": ["The service is provided “as is”, with no guarantee that it is always available or error-free. Always check the PDFs before printing (the service "
                            "verifies the generated numbers, but the final check is yours). To the extent allowed by law, we are not liable for losses linked to using the service."]},
            {"titulo": "Changes",
             "paragrafos": ["These terms may change; the date of the last update is {atualizado}. If the service ever becomes paid, this will be stated clearly before charging."]},
            {"titulo": "Contact", "paragrafos": ["{contacto}"]},
        ],
    },
    "privacidade": {
        "titulo": "Privacy policy",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Summary",
             "paragrafos": ["There are no accounts, no ads and no third-party tracking tools. Your files are deleted from the server within {validade} minutes. "
                            "Usage statistics are aggregate numbers only."]},
            {"titulo": "What data we process",
             "paragrafos": ["The files you upload (template and digits) are processed only to generate the tickets, stay in a temporary folder on the server and are deleted "
                            "after {validade} minutes without activity or when you press “Clear everything”."
                            " The texts you type for the tickets, such as the one on the back, are used only to make the PDFs and are deleted with them; they are not included in statistics or logs, and the text on the back is not included in the code for another device either."
                            " If you put a different text on each ticket (guest names, for example), the chosen column is sent to the server only to make the preview and the PDF. It is handled in memory and is not kept once you receive the response: not on disk, nor in logs, statistics or error messages.",
                            "To know how the service is used, we record counts: how many visits, generations and downloads, the language and theme chosen and the screen type. "
                            "We also record the visit's country (only the code, for example “PT”), which the hosting network deduces from the IP address; we do not keep the IP itself. We never record IP addresses, file names, file contents or the full browser identification.",
                            "The IP address is used only in memory, for moments, to limit the number of requests per minute, and is not stored by us. The hosting provider "
                            "(Render, in Frankfurt, European Union) may record IP addresses in its technical logs.",
                            "For name badges, certificates and place cards, the list of names and the other texts are sent to the server only to make the PDF and are not stored. The counts include only the chosen design and roughly how many names there were (a range)."]},
            {"titulo": "In your browser",
             "paragrafos": ["We store your preferences in your browser (local storage): the language, the visual theme, light or dark mode and the last form values. So you do not "
                            "repeat the work from one year to the next, the digits file may also be kept in your browser (never on our server); “Clear everything” erases it. "
                            "We use no advertising or tracking cookies.",
                            "The draws you make on the draw page (date, title, numbers drawn and link) are kept in a list in your browser, on this device only and without buyers’ names; you can delete each one or all of them on that page.",
                            "The blog videos are on YouTube, owned by Google. The player only opens when you click the video; from then on, YouTube receives your IP address and applies its own privacy rules."]},
            {"titulo": '“My saves”',
             "paragrafos": ['The “Save for next time” button saves the template, digits and options, under the name you choose, only in your own browser; they never reach our server, and you can delete them at any time in the same window.',
                            'If you request a code to use the same save on another device, only the options and the name you gave it (never files) stay on the server, for 90 days; after that the code stops working on its own.']},
            {"titulo": "Legal basis and retention",
             "paragrafos": ["We process this data on the basis of our legitimate interest in providing the service and keeping it secure (GDPR, Article 6(1)(f)). "
                            "Files last minutes; the aggregate counts identify no one."]},
            {"titulo": "Number board",
             "paragrafos": ["On the “Number board” page, the taken numbers, the names you write and the raffle name are saved only in your browser (local storage), until you press “Delete everything” or clear this site's data; some browsers delete them on their own after a while without visits. We do not send them to our server and they are not part of the statistics.",
                            "The names leave the page only when you take them: in the file or the list you save, or in the image, if you choose to show them. Only numbers go to the draw. They are other people's data: it is up to whoever runs the raffle to keep them only as long as needed and to show them only to those who should see them."]},
            {"titulo": "Bingo cards",
             "paragrafos": ["On the “Bingo cards” page, the words and the event name are sent to the server only to make the PDF and are not stored there. The counts include only the type of bingo and roughly how many cards there were (a range). Your choices, the words and what has been drawn stay in your browser (local storage), so the game is not lost, until you press “Start over” or clear this site's data."]},
            {"titulo": "Party sign-up sheets",
             "paragrafos": ["On the party sheets (attendance, tasks and who brings what), what you write is sent to the server only to make the PDF and is not stored. The counts include only the chosen sheet and whether it was blank."]},
            {"titulo": "Table plan",
             "paragrafos": ["On the “Table plan” page, the names you paste, the name of the dinner and the tables are stored only in your browser (local storage), until you press “Delete everything” or clear this site's data. We do not send them to our server and they are not part of any statistics. The names only leave it if you print them. They are other people's data: keep them only as long as you need."]},
            {"titulo": "Your rights",
             "paragrafos": ["You have the right of access, rectification, erasure and objection, and to lodge a complaint with your data protection authority (in Portugal, the "
                            "CNPD, cnpd.pt). As we keep no data that identifies you, in practice there is little to access or erase; if in doubt, talk to us."]},
            {"titulo": "Who is responsible", "paragrafos": ["{responsavel}", "{contacto}"]},
            {"titulo": "Update", "paragrafos": ["Last updated: {atualizado}."]},
        ],
    },
    "contacto": {
        "titulo": "Contact",
        "aviso": "",
        "seccoes": [
            {"titulo": "Get in touch",
             "paragrafos": ["{contacto_pagina}",
                            "If you find an error, tell us what you did and what you expected; do not send your template if it contains personal data."]},
        ],
    },
}
