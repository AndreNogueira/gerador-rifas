"""Guia «Rifa ou outra forma de angariar fundos?» nas 22 línguas (SEO e página `/rifa-ou-outra-forma-de-angariar-fundos`): um guia por TEMA
(não por público, sem o passo da licença), em forma de comparação — rifa numerada vs. venda de bolos, financiamento coletivo (crowdfunding) e
quota extra aos sócios — para quem ainda não decidiu que método usar. Cada língua: título, introdução, 5 passos (um ângulo de comparação por
passo: trabalho, retorno, o que é preciso para começar, prestação de contas e quando cada método faz mais sentido), 3 dicas e a frase final
(comum, ver `comum.py`). O objetivo é ajudar a escolher sem desvalorizar nenhum dos outros métodos (a Google recompensa conteúdo de decisão
honesto, não promocional). As traduções não tiveram revisão nativa."""
from .comum import FIM

DADOS = {
    "pt": {
        "titulo": "Rifa ou outra forma de angariar fundos?",
        "intro": "Antes de escolher como angariar dinheiro para a escola, a associação ou a equipa, vale a pena comparar: uma rifa numerada, a venda de bolos, um financiamento coletivo (crowdfunding) ou uma quota extra aos sócios. Cada método tem o seu trabalho, o seu retorno e a sua forma de prestar contas — este guia ajuda a escolher sem desvalorizar nenhum.",
        "passos": [
            ("Quanto trabalho dá organizar", "A venda de bolos exige cozinhar e vender num só dia, sem preparação longa. As quotas extra são as que dão menos trabalho — só é preciso avisar os sócios. O financiamento coletivo pede uma boa história, fotos e divulgação constante nas redes durante semanas. A rifa fica no meio: imprimir os bilhetes é rápido (o Gerador de Rifas faz isso em minutos), mas vender porta a porta ou entre conhecidos leva o seu tempo, repartido por vários vendedores."),
            ("Quanto pode render", "As quotas extra rendem o que os sócios já têm combinado pagar, sem surpresas nem mais nem menos. A venda de bolos costuma render pouco, por ser limitada a um dia e a quem passa por ali. O financiamento coletivo pode render muito ou quase nada — depende de a história tocar as pessoas certas, e é difícil prever. A rifa tem um retorno mais previsível: o preço do bilhete vezes a tiragem, menos o custo dos prémios, e dá para calcular o lucro esperado antes de imprimir uma folha."),
            ("O que precisa para começar", "Quotas extra só precisam de uma decisão da direção. Bolos precisam de quem cozinhe e de uma mesa num sítio com movimento. Financiamento coletivo precisa de uma plataforma, uma conta bancária ligada e alguém que escreva e divulgue a campanha. A rifa precisa de prémios, de bilhetes numerados (sem nunca repetir um número) e, em muitos países, de confirmar na câmara municipal ou na entidade que regula se é preciso licença ou comunicação prévia — as regras variam, por isso vale sempre a pena perguntar antes de vender."),
            ("Como se presta contas no fim", "Quotas e bolos prestam-se contas de cabeça, com pouco dinheiro envolvido. O financiamento coletivo mostra o valor angariado em tempo real na própria plataforma, visível a quem quiser. A rifa tem a vantagem de um sorteio verificável: com um código público do sorteio (por exemplo, a aleatoriedade pública do drand), qualquer pessoa pode repetir o cálculo e confirmar o número saído, sem ter de confiar só na palavra de quem organizou — útil quando o valor dos prémios é maior e a prestação de contas importa mais."),
            ("Quando faz mais sentido cada método", "Para uma despesa pequena e previsível, a quota extra chega. Para um dia de convívio sem grande ambição de lucro, os bolos servem bem. Para um objetivo com uma história forte e alcance fora do círculo habitual (uma doença, uma obra urgente), o financiamento coletivo tende a render mais. Para um objetivo concreto com um grupo de apoiantes que compram bilhetes com gosto — e quer um sorteio com prémio, verificável e justo — a rifa costuma ser a escolha mais equilibrada entre trabalho, retorno e confiança."),
        ],
        "dicas": [
            "Nenhum método exclui os outros: muitas escolas e associações combinam uma rifa com a venda de bolos no mesmo evento, duplicando as oportunidades de angariar sem duplicar o trabalho.",
            "Comece sempre pelo objetivo (quanto precisa angariar) e escolha o método conforme o prazo e os apoiantes que tem — não o contrário.",
            "Seja qual for o método, registe o que foi angariado e gasto: é o que permite prestar contas com números, não só com a palavra de quem organizou.",
        ],
        "fim": FIM["pt"],
    },
    "en": {
        "titulo": "Raffle or another way to raise funds?",
        "intro": "Before picking how to raise money for the school, the association or the team, it is worth comparing a numbered raffle with a bake sale, crowdfunding or an extra due from members. Each method takes its own effort, brings its own return and is accounted for differently — this guide helps you choose without talking any of them down.",
        "passos": [
            ("How much work it takes to set up", "A bake sale needs baking and selling on a single day, with no long preparation. Extra dues take the least work — members just need to be told. Crowdfunding needs a good story, photos and steady promotion on social media over several weeks. A raffle sits in between: printing the tickets is quick (the Raffle Generator does it in minutes), but selling them door to door or among acquaintances takes time, shared across several sellers."),
            ("How much it can actually raise", "Extra dues raise exactly what members already agreed to pay, no more and no less. A bake sale usually raises little, limited to one day and to whoever walks by. Crowdfunding can raise a lot or almost nothing — it depends on the story reaching the right people, and it is hard to predict. A raffle has a more predictable return: ticket price times print run, minus the cost of the prizes, so you can work out the expected profit before printing a single sheet."),
            ("What you need to get started", "Extra dues only need a decision from the board. A bake sale needs someone to bake and a table in a busy spot. Crowdfunding needs a platform, a linked bank account and someone to write and promote the campaign. A raffle needs prizes, numbered tickets (never repeating a number) and, in many places, checking with the local authority or regulator whether a licence or notification is required — the rules vary, so it is always worth asking before selling."),
            ("How you account for the money afterwards", "Dues and bake sales are easy to account for in your head, with little money involved. Crowdfunding shows the amount raised in real time on the platform itself, visible to anyone. A raffle has the advantage of a verifiable draw: with a public draw code (for example, drand's public randomness), anyone can redo the calculation and confirm the winning number, without having to trust the organiser's word alone — useful when the prizes are worth more and accountability matters more."),
            ("When each method makes the most sense", "For a small, predictable expense, an extra due is enough. For a social afternoon with no big ambition for profit, a bake sale works fine. For a cause with a strong story and reach beyond your usual circle (an illness, an urgent repair), crowdfunding tends to raise more. For a concrete goal with a group of supporters who enjoy buying tickets — and you want a prize draw that is verifiable and fair — a raffle is usually the best balance of effort, return and trust."),
        ],
        "dicas": [
            "No method rules out the others: many schools and associations run a raffle alongside a bake sale at the same event, doubling the chances to raise money without doubling the work.",
            "Start from the goal (how much you need to raise) and pick the method to fit your deadline and your supporters — not the other way round.",
            "Whichever method you choose, keep a record of what was raised and spent: that is what lets you account for it with numbers, not just the organiser's word.",
        ],
        "fim": FIM["en"],
    },
    "es": {
        "titulo": "¿Rifa u otra forma de recaudar fondos?",
        "intro": "Antes de elegir cómo recaudar dinero para la escuela, la asociación o el equipo, conviene comparar una rifa numerada con la venta de pasteles, un crowdfunding o una cuota extra a los socios. Cada método exige su propio esfuerzo, da su propio rendimiento y se rinde cuentas de forma distinta: esta guía ayuda a elegir sin desprestigiar ninguno.",
        "passos": [
            ("Cuánto trabajo da organizarlo", "La venta de pasteles exige hornear y vender en un solo día, sin preparación larga. La cuota extra es la que menos trabajo da: solo hay que avisar a los socios. El crowdfunding pide una buena historia, fotos y difusión constante en redes durante varias semanas. La rifa queda en medio: imprimir los boletos es rápido (el Generador de Rifas lo hace en minutos), pero venderlos de puerta en puerta o entre conocidos lleva su tiempo, repartido entre varios vendedores."),
            ("Cuánto puede llegar a rendir", "La cuota extra rinde exactamente lo que los socios ya acordaron pagar, ni más ni menos. La venta de pasteles suele rendir poco, al limitarse a un día y a quien pase por allí. El crowdfunding puede rendir mucho o casi nada: depende de que la historia llegue a las personas adecuadas, y es difícil de prever. La rifa tiene un rendimiento más previsible: el precio del boleto por la tirada, menos el coste de los premios, lo que permite calcular el beneficio esperado antes de imprimir una sola hoja."),
            ("Qué se necesita para empezar", "La cuota extra solo necesita una decisión de la junta. Los pasteles necesitan a alguien que los hornee y una mesa en un sitio con movimiento. El crowdfunding necesita una plataforma, una cuenta bancaria vinculada y alguien que escriba y difunda la campaña. La rifa necesita premios, boletos numerados (sin repetir nunca un número) y, en muchos países, comprobar en el ayuntamiento o el organismo regulador si hace falta una licencia o una comunicación previa: las normas varían, así que siempre conviene preguntar antes de vender."),
            ("Cómo se rinden cuentas al final", "Las cuotas y los pasteles se rinden cuentas de memoria, con poco dinero de por medio. El crowdfunding muestra lo recaudado en tiempo real en la propia plataforma, visible para quien quiera verlo. La rifa tiene la ventaja de un sorteo verificable: con un código público del sorteo (por ejemplo, la aleatoriedad pública de drand), cualquiera puede repetir el cálculo y confirmar el número salido, sin tener que fiarse solo de la palabra de quien organizó, algo útil cuando los premios valen más y rendir cuentas importa más."),
            ("Cuándo tiene más sentido cada método", "Para un gasto pequeño y previsible, basta la cuota extra. Para una tarde de convivencia sin grandes ambiciones de beneficio, los pasteles funcionan bien. Para una causa con una historia potente y alcance fuera del círculo habitual (una enfermedad, una obra urgente), el crowdfunding suele rendir más. Para un objetivo concreto con un grupo de seguidores que compran boletos con gusto, y se quiere un sorteo con premio, verificable y justo, la rifa suele ser el equilibrio más razonable entre esfuerzo, rendimiento y confianza."),
        ],
        "dicas": [
            "Ningún método excluye a los demás: muchas escuelas y asociaciones combinan una rifa con la venta de pasteles en el mismo evento, duplicando las oportunidades de recaudar sin duplicar el trabajo.",
            "Empiece siempre por el objetivo (cuánto necesita recaudar) y elija el método según el plazo y los apoyos que tenga, nunca al revés.",
            "Sea cual sea el método, lleve un registro de lo recaudado y lo gastado: es lo que permite rendir cuentas con números, no solo con la palabra de quien organizó.",
        ],
        "fim": FIM["es"],
    },
    "fr": {
        "titulo": "Tombola ou autre collecte de fonds ?",
        "intro": "Avant de choisir comment récolter de l'argent pour l'école, l'association ou l'équipe, mieux vaut comparer une tombola numérotée, une vente de gâteaux, un financement participatif ou une cotisation supplémentaire. Chaque méthode demande son propre effort, rapporte différemment et se justifie autrement — ce guide aide à choisir sans dénigrer aucune.",
        "passos": [
            ("Combien de travail ça demande", "La vente de gâteaux se fait en une seule journée, sans longue préparation. La cotisation supplémentaire demande le moins de travail : il suffit de prévenir les membres. Le financement participatif exige une bonne histoire et une promotion constante pendant plusieurs semaines. La tombola est entre les deux : imprimer les billets est rapide, mais les vendre prend du temps, réparti entre plusieurs vendeurs."),
            ("Combien ça peut rapporter", "La cotisation rapporte exactement ce qui a été convenu, ni plus ni moins. La vente de gâteaux rapporte souvent peu, limitée à une journée. Le financement participatif peut rapporter beaucoup ou presque rien, selon que l'histoire touche les bonnes personnes. La tombola a un rendement plus prévisible : le prix du billet multiplié par le tirage, moins le coût des lots."),
            ("Ce qu'il faut pour commencer", "La cotisation ne demande qu'une décision du bureau. La vente de gâteaux demande quelqu'un pour cuisiner et une table bien placée. Le financement participatif demande une plateforme et une campagne bien écrite. La tombola demande des lots, des billets numérotés sans jamais répéter un numéro et, souvent, une vérification auprès de la mairie si une autorisation est nécessaire."),
            ("Comment rendre des comptes à la fin", "Les cotisations et les gâteaux se justifient de mémoire, avec peu d'argent en jeu. Le financement participatif affiche le montant collecté en temps réel sur la plateforme. La tombola a l'avantage d'un tirage vérifiable : avec un code public du tirage, n'importe qui peut refaire le calcul et confirmer le numéro gagnant, sans se fier uniquement à la parole de l'organisateur."),
            ("Quand chaque méthode a le plus de sens", "Pour une petite dépense prévisible, la cotisation suffit. Pour un après-midi convivial sans grande ambition, les gâteaux conviennent. Pour une cause avec une histoire forte et un large public, le financement participatif rapporte souvent plus. Pour un objectif concret avec des sympathisants qui aiment acheter des billets, la tombola reste souvent le meilleur équilibre entre effort, rendement et confiance."),
        ],
        "dicas": [
            "Aucune méthode n'exclut les autres : beaucoup d'écoles combinent une tombola et une vente de gâteaux lors du même événement, pour doubler les occasions de collecter sans doubler le travail.",
            "Commencez toujours par l'objectif (combien il faut récolter) et choisissez la méthode selon le délai et les soutiens disponibles, jamais l'inverse.",
            "Quelle que soit la méthode, gardez une trace de ce qui a été récolté et dépensé : c'est ce qui permet de rendre des comptes avec des chiffres, pas seulement avec la parole de l'organisateur.",
        ],
        "fim": FIM["fr"],
    },
    "de": {
        "titulo": "Tombola oder eine andere Art, Geld zu sammeln?",
        "intro": "Bevor man entscheidet, wie man für die Schule, den Verein oder das Team Geld sammelt, lohnt sich ein Vergleich: eine nummerierte Tombola, ein Kuchenverkauf, Crowdfunding oder ein zusätzlicher Mitgliedsbeitrag. Jede Methode kostet ihren eigenen Aufwand, bringt ihren eigenen Ertrag und wird anders gerechtfertigt — dieser Leitfaden hilft bei der Wahl, ohne eine davon schlechtzureden.",
        "passos": [
            ("Wie viel Arbeit die Organisation macht", "Ein Kuchenverkauf findet an einem einzigen Tag statt, ohne lange Vorbereitung. Ein zusätzlicher Beitrag macht am wenigsten Arbeit: Man muss die Mitglieder nur informieren. Crowdfunding braucht eine gute Geschichte und wochenlange Werbung. Die Tombola liegt dazwischen: Lose drucken geht schnell, der Verkauf aber dauert, verteilt auf mehrere Verkäufer."),
            ("Wie viel es wirklich einbringt", "Der Zusatzbeitrag bringt genau das, was vereinbart wurde. Der Kuchenverkauf bringt meist wenig, begrenzt auf einen Tag. Crowdfunding kann viel oder fast nichts einbringen — das hängt davon ab, ob die Geschichte die richtigen Leute erreicht. Die Tombola hat einen vorhersehbareren Ertrag: Lospreis mal Auflage, abzüglich der Kosten für die Preise."),
            ("Was man zum Start braucht", "Der Zusatzbeitrag braucht nur einen Vorstandsbeschluss. Der Kuchenverkauf braucht jemanden zum Backen und einen belebten Tisch. Crowdfunding braucht eine Plattform und eine gut geschriebene Kampagne. Die Tombola braucht Preise, nummerierte Lose ohne Wiederholung und oft eine Prüfung bei der zuständigen Behörde, ob eine Genehmigung nötig ist."),
            ("Wie man am Ende Rechenschaft ablegt", "Beiträge und Kuchen lassen sich mit wenig Geld im Kopf abrechnen. Crowdfunding zeigt den gesammelten Betrag in Echtzeit auf der Plattform. Die Tombola hat den Vorteil einer überprüfbaren Ziehung: Mit einer öffentlichen Zahl kann jeder die Berechnung wiederholen und die Gewinnzahl bestätigen, ohne nur dem Wort des Veranstalters zu vertrauen."),
            ("Wann welche Methode am meisten Sinn ergibt", "Für eine kleine, vorhersehbare Ausgabe reicht der Zusatzbeitrag. Für einen geselligen Nachmittag ohne große Gewinnabsicht passt der Kuchenverkauf. Für eine Sache mit starker Geschichte und großer Reichweite bringt Crowdfunding oft mehr. Für ein konkretes Ziel mit Unterstützern, die gern Lose kaufen, bleibt die Tombola oft die beste Balance aus Aufwand, Ertrag und Vertrauen."),
        ],
        "dicas": [
            "Keine Methode schließt die anderen aus: Viele Schulen kombinieren eine Tombola mit einem Kuchenverkauf bei derselben Veranstaltung und verdoppeln so die Chancen, ohne die Arbeit zu verdoppeln.",
            "Beginnen Sie immer mit dem Ziel (wie viel gesammelt werden muss) und wählen Sie die Methode nach Frist und Unterstützern — nie umgekehrt.",
            "Egal welche Methode: Führen Sie Buch über das Gesammelte und Ausgegebene — nur so lässt sich mit Zahlen Rechenschaft ablegen, nicht nur mit dem Wort des Veranstalters.",
        ],
        "fim": FIM["de"],
    },
    "it": {
        "titulo": "Lotteria o altra raccolta fondi?",
        "intro": "Prima di scegliere come raccogliere soldi per la scuola, l'associazione o la squadra, conviene confrontare una lotteria numerata, una vendita di dolci, una raccolta fondi online (crowdfunding) o una quota extra ai soci. Ogni metodo richiede il suo impegno, rende in modo diverso e si rendiconta in modo diverso — questa guida aiuta a scegliere senza sminuire nessuno.",
        "passos": [
            ("Quanto lavoro richiede organizzarla", "La vendita di dolci si fa in un solo giorno, senza lunga preparazione. La quota extra richiede il minimo lavoro: basta avvisare i soci. Il crowdfunding chiede una buona storia e promozione costante per settimane. La lotteria sta nel mezzo: stampare i biglietti è rapido, ma venderli richiede tempo, diviso tra più venditori."),
            ("Quanto può davvero rendere", "La quota extra rende esattamente quanto concordato. La vendita di dolci rende spesso poco, limitata a un giorno. Il crowdfunding può rendere molto o quasi niente, a seconda che la storia raggiunga le persone giuste. La lotteria ha un rendimento più prevedibile: prezzo del biglietto per tiratura, meno il costo dei premi."),
            ("Cosa serve per iniziare", "La quota extra richiede solo una decisione del direttivo. I dolci richiedono chi cucina e un tavolo in un posto di passaggio. Il crowdfunding richiede una piattaforma e una campagna ben scritta. La lotteria richiede premi, biglietti numerati senza mai ripetere un numero e, spesso, verificare presso il comune se serve un'autorizzazione."),
            ("Come si rendicontano i soldi alla fine", "Quote e dolci si rendicontano a memoria, con poco denaro in gioco. Il crowdfunding mostra l'importo raccolto in tempo reale sulla piattaforma. La lotteria ha il vantaggio di un'estrazione verificabile: con un codice pubblico dell'estrazione, chiunque può rifare il calcolo e confermare il numero vincente, senza fidarsi solo della parola dell'organizzatore."),
            ("Quando conviene di più ciascun metodo", "Per una spesa piccola e prevedibile basta la quota extra. Per un pomeriggio conviviale senza grandi ambizioni vanno bene i dolci. Per una causa con una storia forte e un pubblico ampio il crowdfunding rende spesso di più. Per un obiettivo concreto con sostenitori che comprano volentieri i biglietti, la lotteria resta spesso l'equilibrio migliore tra impegno, resa e fiducia."),
        ],
        "dicas": [
            "Nessun metodo esclude gli altri: molte scuole abbinano una lotteria a una vendita di dolci nello stesso evento, raddoppiando le occasioni di raccolta senza raddoppiare il lavoro.",
            "Parta sempre dall'obiettivo (quanto serve raccogliere) e scelga il metodo in base al tempo disponibile e ai sostenitori, mai il contrario.",
            "Qualunque sia il metodo, tenga un registro di quanto raccolto e speso: solo così si rendiconta con numeri, non solo con la parola dell'organizzatore.",
        ],
        "fim": FIM["it"],
    },
    "nl": {
        "titulo": "Loterij of andere manier geld inzamelen?",
        "intro": "Voordat je kiest hoe je geld inzamelt voor de school, de vereniging of het team, is het de moeite waard om een genummerde loterij te vergelijken met een cake sale, crowdfunding of een extra contributie. Elke methode kost eigen moeite, levert anders op en wordt anders verantwoord — deze gids helpt kiezen zonder er een af te kraken.",
        "passos": [
            ("Hoeveel werk het kost om te organiseren", "Een cake sale gebeurt op één dag, zonder lange voorbereiding. Extra contributie kost het minste werk: je hoeft de leden alleen te informeren. Crowdfunding vraagt een goed verhaal en wekenlange promotie. De loterij zit ertussenin: loten drukken gaat snel, maar verkopen kost tijd, verdeeld over meerdere verkopers."),
            ("Hoeveel het echt oplevert", "Extra contributie levert precies op wat afgesproken is. Een cake sale levert vaak weinig op, beperkt tot één dag. Crowdfunding kan veel of bijna niets opleveren, afhankelijk van of het verhaal de juiste mensen bereikt. De loterij heeft een voorspelbaardere opbrengst: lotprijs maal oplage, min de kosten van de prijzen."),
            ("Wat je nodig hebt om te beginnen", "Extra contributie vraagt alleen een besluit van het bestuur. Een cake sale vraagt iemand om te bakken en een tafel op een drukke plek. Crowdfunding vraagt een platform en een goed geschreven campagne. De loterij vraagt prijzen, genummerde loten zonder herhaling en vaak een check bij de gemeente of een vergunning nodig is."),
            ("Hoe je achteraf verantwoording aflegt", "Contributie en cake sales reken je met weinig geld makkelijk na. Crowdfunding toont het opgehaalde bedrag in realtime op het platform. De loterij heeft het voordeel van een controleerbare trekking: met een openbare trekkingscodewaarde kan iedereen de berekening overdoen en het winnende nummer bevestigen, zonder enkel op het woord van de organisator te vertrouwen."),
            ("Wanneer elke methode het meest logisch is", "Voor een kleine, voorspelbare uitgave volstaat extra contributie. Voor een gezellige middag zonder grote winstambitie werkt een cake sale prima. Voor een doel met een sterk verhaal en groot bereik levert crowdfunding vaak meer op. Voor een concreet doel met supporters die graag loten kopen, blijft de loterij vaak de beste balans tussen moeite, opbrengst en vertrouwen."),
        ],
        "dicas": [
            "Geen enkele methode sluit de andere uit: veel scholen combineren een loterij met een cake sale op hetzelfde evenement, wat de kansen verdubbelt zonder het werk te verdubbelen.",
            "Begin altijd bij het doel (hoeveel je moet ophalen) en kies de methode op basis van de deadline en de supporters die je hebt — nooit andersom.",
            "Welke methode je ook kiest, houd bij wat er is opgehaald en uitgegeven: dat is wat verantwoording met cijfers mogelijk maakt, niet alleen het woord van de organisator.",
        ],
        "fim": FIM["nl"],
    },
    "pl": {
        "titulo": "Loteria fantowa czy inny sposób na zbiórkę?",
        "intro": "Zanim wybierzesz, jak zebrać pieniądze dla szkoły, stowarzyszenia czy drużyny, warto porównać numerowaną loterię fantową z kiermaszem ciast, zbiórką crowdfundingową i dodatkową składką członkowską. Każdy sposób wymaga innego wysiłku, inaczej się zwraca i inaczej się z niego rozlicza — ten przewodnik pomaga wybrać, nie deprecjonując żadnego.",
        "passos": [
            ("Ile pracy wymaga organizacja", "Kiermasz ciast odbywa się jednego dnia, bez długiego przygotowania. Dodatkowa składka wymaga najmniej pracy — wystarczy poinformować członków. Crowdfunding wymaga dobrej historii i tygodni promocji. Loteria jest pośrodku: druk losów jest szybki, ale sprzedaż zajmuje czas, podzielony między sprzedawców."),
            ("Ile naprawdę może przynieść", "Dodatkowa składka przynosi dokładnie to, co ustalono. Kiermasz ciast zwykle przynosi niewiele, ograniczony do jednego dnia. Crowdfunding może przynieść dużo albo prawie nic, zależnie od tego, czy historia dotrze do właściwych osób. Loteria ma bardziej przewidywalny zwrot: cena losu razy nakład, minus koszt nagród."),
            ("Co potrzeba na start", "Dodatkowa składka wymaga tylko decyzji zarządu. Kiermasz ciast wymaga kogoś do pieczenia i stolika w ruchliwym miejscu. Crowdfunding wymaga platformy i dobrze napisanej kampanii. Loteria wymaga nagród, numerowanych losów bez powtórzeń i często sprawdzenia w urzędzie, czy potrzebne jest zezwolenie."),
            ("Jak się rozlicza na koniec", "Składki i ciasta rozlicza się z pamięci, przy niewielkich kwotach. Crowdfunding pokazuje zebraną kwotę w czasie rzeczywistym na platformie. Loteria ma przewagę sprawdzalnego losowania: z publicznym kodem losowania każdy może powtórzyć obliczenie i potwierdzić wylosowany numer, bez polegania wyłącznie na słowie organizatora."),
            ("Kiedy który sposób ma najwięcej sensu", "Na mały, przewidywalny wydatek wystarczy dodatkowa składka. Na spotkanie towarzyskie bez wielkich ambicji zarobkowych sprawdzi się kiermasz ciast. Na cel z mocną historią i szerokim zasięgiem crowdfunding zwykle przynosi więcej. Na konkretny cel z grupą sympatyków, którzy chętnie kupują losy, loteria zwykle najlepiej łączy wysiłek, zwrot i zaufanie."),
        ],
        "dicas": [
            "Żaden sposób nie wyklucza innych: wiele szkół łączy loterię z kiermaszem ciast na tej samej imprezie, podwajając szanse na zbiórkę bez podwajania pracy.",
            "Zacznij zawsze od celu (ile trzeba zebrać) i dobierz metodę do terminu i wsparcia, jakie masz — nigdy odwrotnie.",
            "Niezależnie od metody, prowadź zapis tego, co zebrano i wydano: to pozwala rozliczyć się liczbami, a nie tylko słowem organizatora.",
        ],
        "fim": FIM["pl"],
    },
    "sv": {
        "titulo": "Lotteri eller annat sätt att samla in pengar?",
        "intro": "Innan ni väljer hur ni samlar in pengar till skolan, föreningen eller laget är det värt att jämföra ett numrerat lotteri med en kakförsäljning, crowdfunding eller en extra medlemsavgift. Varje metod kräver sin egen insats, ger olika avkastning och redovisas olika — den här guiden hjälper er att välja utan att nedvärdera någon.",
        "passos": [
            ("Hur mycket arbete det kräver", "En kakförsäljning sker på en enda dag, utan lång förberedelse. Extra avgift kräver minst arbete — man behöver bara informera medlemmarna. Crowdfunding kräver en bra historia och veckors marknadsföring. Lotteriet ligger däremellan: lotterna skrivs ut snabbt, men försäljningen tar tid, fördelad på flera säljare."),
            ("Hur mycket det faktiskt kan ge", "Extra avgift ger exakt det som bestämts. Kakförsäljning ger ofta lite, begränsat till en dag. Crowdfunding kan ge mycket eller nästan inget, beroende på om historien når rätt personer. Lotteriet har en mer förutsägbar avkastning: lottpris gånger upplaga, minus kostnaden för vinsterna."),
            ("Vad som krävs för att komma igång", "Extra avgift kräver bara ett styrelsebeslut. Kakförsäljning kräver någon som bakar och ett bord på en livlig plats. Crowdfunding kräver en plattform och en välskriven kampanj. Lotteriet kräver vinster, numrerade lotter utan upprepning och ofta en kontroll hos kommunen om tillstånd behövs."),
            ("Hur man redovisar pengarna efteråt", "Avgifter och kakor går att redovisa ur minnet, med lite pengar inblandade. Crowdfunding visar insamlat belopp i realtid på plattformen. Lotteriet har fördelen av en kontrollerbar dragning: med en offentlig dragningskod kan vem som helst göra om beräkningen och bekräfta det vinnande numret, utan att bara lita på arrangörens ord."),
            ("När varje metod passar bäst", "För en liten, förutsägbar utgift räcker extra avgift. För en trevlig eftermiddag utan stora vinstambitioner passar kakförsäljning bra. För en sak med en stark historia och stor räckvidd ger crowdfunding ofta mer. För ett konkret mål med anhängare som gärna köper lotter är lotteriet ofta den bästa balansen mellan insats, avkastning och förtroende."),
        ],
        "dicas": [
            "Ingen metod utesluter de andra: många skolor kombinerar ett lotteri med en kakförsäljning vid samma tillfälle, vilket dubblar chanserna utan att dubbla arbetet.",
            "Utgå alltid från målet (hur mycket som behöver samlas in) och välj metod efter tidsram och stöd ni har — aldrig tvärtom.",
            "Oavsett metod, för bok över vad som samlats in och spenderats: det är det som gör det möjligt att redovisa med siffror, inte bara arrangörens ord.",
        ],
        "fim": FIM["sv"],
    },
    "cs": {
        "titulo": "Tombola, nebo jiný způsob sbírky?",
        "intro": "Než se rozhodnete, jak vybrat peníze pro školu, spolek nebo tým, vyplatí se porovnat číslovanou tombolu s prodejem koláčů, crowdfundingem nebo mimořádným členským příspěvkem. Každý způsob stojí jiné úsilí, jinak se vrací a jinak se z něj vyúčtuje — tento průvodce pomáhá vybrat, aniž by jakýkoli z nich shazoval.",
        "passos": [
            ("Kolik práce dá organizace", "Prodej koláčů probíhá jediný den, bez dlouhé přípravy. Mimořádný příspěvek dá nejméně práce — stačí informovat členy. Crowdfunding vyžaduje dobrý příběh a týdny propagace. Tombola je uprostřed: tisk losů je rychlý, ale prodej zabere čas rozdělený mezi více prodejců."),
            ("Kolik to může skutečně vynést", "Mimořádný příspěvek vynese přesně to, co bylo domluveno. Prodej koláčů obvykle vynese málo, omezený na jeden den. Crowdfunding může vynést hodně nebo skoro nic, podle toho, zda příběh osloví správné lidi. Tombola má předvídatelnější výnos: cena losu krát náklad, minus cena cen."),
            ("Co je potřeba na začátek", "Mimořádný příspěvek potřebuje jen rozhodnutí výboru. Koláče potřebují někoho, kdo upeče, a stůl na rušném místě. Crowdfunding potřebuje platformu a dobře napsanou kampaň. Tombola potřebuje ceny, číslované losy bez opakování a často ověření na úřadě, zda je třeba povolení."),
            ("Jak se nakonec vyúčtuje", "Příspěvky a koláče se vyúčtují z hlavy, s malými penězi ve hře. Crowdfunding ukazuje vybranou částku v reálném čase na platformě. Tombola má výhodu ověřitelného losování: s veřejným semenem si může kdokoli zopakovat výpočet a potvrdit vylosované číslo, aniž by musel věřit jen slovu organizátora."),
            ("Kdy dává smysl který způsob", "Pro malý, předvídatelný výdaj stačí mimořádný příspěvek. Pro příjemné odpoledne bez velkých ambicí na zisk se hodí koláče. Pro věc se silným příběhem a širokým dosahem crowdfunding obvykle vynese víc. Pro konkrétní cíl se skupinou příznivců, kteří rádi kupují losy, zůstává tombola obvykle nejlepší rovnováhou mezi úsilím, výnosem a důvěrou."),
        ],
        "dicas": [
            "Žádný způsob nevylučuje ostatní: mnoho škol kombinuje tombolu s prodejem koláčů na stejné akci, čímž zdvojnásobí šance na výběr bez zdvojnásobení práce.",
            "Vždy začněte cílem (kolik je třeba vybrat) a vyberte způsob podle termínu a podpory, kterou máte — nikdy naopak.",
            "Ať zvolíte jakýkoli způsob, veďte si záznam o vybraném a utraceném: jen tak lze vyúčtovat čísly, ne pouze slovem organizátora.",
        ],
        "fim": FIM["cs"],
    },
    "ro": {
        "titulo": "Tombolă sau alt mod de strângere fonduri?",
        "intro": "Înainte de a alege cum strângeți bani pentru școală, asociație sau echipă, merită comparată o tombolă numerotată cu o vânzare de prăjituri, un crowdfunding sau o cotizație suplimentară. Fiecare metodă cere un efort propriu, aduce un randament diferit și se justifică altfel — acest ghid ajută la alegere fără a desconsidera vreuna.",
        "passos": [
            ("Cât de multă muncă cere organizarea", "Vânzarea de prăjituri se face într-o singură zi, fără pregătire lungă. Cotizația suplimentară cere cea mai puțină muncă — e nevoie doar să anunțați membrii. Crowdfundingul cere o poveste bună și promovare constantă săptămâni la rând. Tombola e la mijloc: tipărirea biletelor e rapidă, dar vânzarea lor cere timp, împărțit între mai mulți vânzători."),
            ("Cât poate aduce cu adevărat", "Cotizația suplimentară aduce exact ce s-a stabilit. Vânzarea de prăjituri aduce de obicei puțin, limitată la o zi. Crowdfundingul poate aduce mult sau aproape nimic, în funcție de cât de bine ajunge povestea la oamenii potriviți. Tombola are un randament mai previzibil: prețul biletului înmulțit cu tirajul, minus costul premiilor."),
            ("Ce e nevoie pentru a începe", "Cotizația suplimentară cere doar o decizie a comitetului. Prăjiturile cer pe cineva care să gătească și o masă într-un loc circulat. Crowdfundingul cere o platformă și o campanie bine scrisă. Tombola cere premii, bilete numerotate fără repetare și, adesea, verificarea la primărie dacă e nevoie de autorizație."),
            ("Cum se dau socoteli la final", "Cotizațiile și prăjiturile se justifică din memorie, cu bani puțini implicați. Crowdfundingul arată suma strânsă în timp real pe platformă. Tombola are avantajul unei extrageri verificabile: cu un cod public al tragerii, oricine poate reface calculul și confirma numărul câștigător, fără să se bazeze doar pe cuvântul organizatorului."),
            ("Când are mai mult sens fiecare metodă", "Pentru o cheltuială mică și previzibilă, ajunge cotizația suplimentară. Pentru o după-amiază plăcută fără mari ambiții de câștig, prăjiturile merg bine. Pentru o cauză cu o poveste puternică și impact larg, crowdfundingul aduce de obicei mai mult. Pentru un obiectiv concret cu susținători care cumpără bilete cu plăcere, tombola rămâne adesea cel mai bun echilibru între efort, randament și încredere."),
        ],
        "dicas": [
            "Nicio metodă nu le exclude pe celelalte: multe școli combină o tombolă cu o vânzare de prăjituri la același eveniment, dublând șansele de strângere fără a dubla munca.",
            "Porniți mereu de la obiectiv (cât trebuie strâns) și alegeți metoda în funcție de termen și de susținătorii pe care îi aveți — niciodată invers.",
            "Indiferent de metodă, țineți evidența a ceea ce s-a strâns și cheltuit: asta permite să dați socoteală cu cifre, nu doar cu cuvântul organizatorului.",
        ],
        "fim": FIM["ro"],
    },
    "el": {
        "titulo": "Λαχειοφόρος ή άλλη συγκέντρωση χρημάτων;",
        "intro": "Πριν επιλέξετε πώς θα συγκεντρώσετε χρήματα για το σχολείο, τον σύλλογο ή την ομάδα, αξίζει να συγκρίνετε μια αριθμημένη λαχειοφόρο με μια πώληση γλυκών, μια χρηματοδότηση από το πλήθος (crowdfunding) ή μια έκτακτη συνδρομή μελών. Κάθε μέθοδος απαιτεί τη δική της προσπάθεια, αποδίδει διαφορετικά και λογοδοτείται διαφορετικά — αυτός ο οδηγός βοηθά να επιλέξετε χωρίς να υποτιμήσετε καμία.",
        "passos": [
            ("Πόση δουλειά απαιτεί η οργάνωση", "Η πώληση γλυκών γίνεται σε μία μόνο ημέρα, χωρίς μεγάλη προετοιμασία. Η έκτακτη συνδρομή απαιτεί την λιγότερη δουλειά — αρκεί να ενημερωθούν τα μέλη. Το crowdfunding θέλει μια καλή ιστορία και συνεχή προβολή για εβδομάδες. Η λαχειοφόρος είναι ενδιάμεση: η εκτύπωση λαχνών είναι γρήγορη, αλλά η πώλησή τους παίρνει χρόνο, μοιρασμένο σε πολλούς πωλητές."),
            ("Πόσα μπορεί πραγματικά να αποδώσει", "Η έκτακτη συνδρομή αποδίδει ακριβώς όσα συμφωνήθηκαν. Η πώληση γλυκών συνήθως αποδίδει λίγα, περιορισμένη σε μία ημέρα. Το crowdfunding μπορεί να αποδώσει πολλά ή σχεδόν τίποτα, ανάλογα με το αν η ιστορία φτάσει στους σωστούς ανθρώπους. Η λαχειοφόρος έχει πιο προβλέψιμη απόδοση: τιμή λαχνού επί παραγωγή, μείον το κόστος των δώρων."),
            ("Τι χρειάζεται για να ξεκινήσετε", "Η έκτακτη συνδρομή χρειάζεται μόνο απόφαση του διοικητικού συμβουλίου. Τα γλυκά χρειάζονται κάποιον που μαγειρεύει και ένα τραπέζι σε σημείο με κίνηση. Το crowdfunding χρειάζεται μια πλατφόρμα και μια καλά γραμμένη καμπάνια. Η λαχειοφόρος χρειάζεται δώρα, αριθμημένους λαχνούς χωρίς επανάληψη και, συχνά, έλεγχο στον δήμο αν απαιτείται άδεια."),
            ("Πώς λογοδοτείτε στο τέλος", "Οι συνδρομές και τα γλυκά λογοδοτούνται από μνήμης, με λίγα χρήματα στο παιχνίδι. Το crowdfunding δείχνει το ποσό σε πραγματικό χρόνο στην πλατφόρμα. Η λαχειοφόρος έχει το πλεονέκτημα μιας επαληθεύσιμης κλήρωσης: με έναν δημόσιο κωδικό κλήρωσης, οποιοσδήποτε μπορεί να επαναλάβει τον υπολογισμό και να επιβεβαιώσει τον αριθμό που κληρώθηκε, χωρίς να βασίζεται μόνο στον λόγο του διοργανωτή."),
            ("Πότε έχει περισσότερο νόημα κάθε μέθοδος", "Για μια μικρή, προβλέψιμη δαπάνη αρκεί η έκτακτη συνδρομή. Για ένα ευχάριστο απόγευμα χωρίς μεγάλες φιλοδοξίες κέρδους ταιριάζουν τα γλυκά. Για έναν σκοπό με δυνατή ιστορία και ευρεία απήχηση το crowdfunding συνήθως αποδίδει περισσότερα. Για έναν συγκεκριμένο στόχο με υποστηρικτές που αγοράζουν πρόθυμα λαχνούς, η λαχειοφόρος παραμένει συχνά η καλύτερη ισορροπία ανάμεσα σε προσπάθεια, απόδοση και εμπιστοσύνη."),
        ],
        "dicas": [
            "Καμία μέθοδος δεν αποκλείει τις άλλες: πολλά σχολεία συνδυάζουν λαχειοφόρο με πώληση γλυκών στην ίδια εκδήλωση, διπλασιάζοντας τις ευκαιρίες χωρίς να διπλασιάζουν τη δουλειά.",
            "Ξεκινήστε πάντα από τον στόχο (πόσα χρειάζεται να συγκεντρωθούν) και επιλέξτε τη μέθοδο ανάλογα με την προθεσμία και τους υποστηρικτές που έχετε — ποτέ αντίστροφα.",
            "Όποια μέθοδο κι αν διαλέξετε, κρατήστε καταγραφή όσων συγκεντρώθηκαν και ξοδεύτηκαν: αυτό επιτρέπει τη λογοδοσία με αριθμούς, όχι μόνο με τον λόγο του διοργανωτή.",
        ],
        "fim": FIM["el"],
    },
    "ru": {
        "titulo": "Лотерея или другой способ собрать деньги?",
        "intro": "Прежде чем выбрать, как собрать деньги для школы, объединения или команды, стоит сравнить нумерованную лотерею с продажей выпечки, краудфандингом или дополнительным членским взносом. Каждый способ требует своих усилий, приносит разную отдачу и по-разному отчитывается — этот гид помогает выбрать, не принижая ни один из них.",
        "passos": [
            ("Сколько труда требует организация", "Продажа выпечки проходит за один день, без долгой подготовки. Дополнительный взнос требует меньше всего труда — достаточно предупредить членов. Краудфандинг требует хорошей истории и постоянной рекламы в течение недель. Лотерея посередине: напечатать билеты быстро, но продать их — время, разделённое между несколькими продавцами."),
            ("Сколько это реально приносит", "Дополнительный взнос приносит ровно то, о чём договорились. Продажа выпечки обычно приносит немного, ограниченная одним днём. Краудфандинг может принести много или почти ничего — зависит от того, дойдёт ли история до нужных людей. У лотереи отдача предсказуемее: цена билета умноженная на тираж, минус стоимость призов."),
            ("Что нужно для старта", "Дополнительный взнос требует лишь решения правления. Для выпечки нужен тот, кто печёт, и стол в людном месте. Краудфандинг требует платформы и хорошо написанной кампании. Лотерея требует призов, нумерованных билетов без повторов и часто проверки в мэрии, не нужно ли разрешение."),
            ("Как потом отчитываться о деньгах", "Взносы и выпечку легко учесть в уме, при небольших суммах. Краудфандинг показывает собранную сумму в реальном времени на платформе. У лотереи есть преимущество проверяемого розыгрыша: с публичным кодом розыгрыша любой может повторить расчёт и подтвердить выигрышный номер, не доверяя лишь слову организатора."),
            ("Когда какой способ имеет больше смысла", "Для небольшого, предсказуемого расхода хватит дополнительного взноса. Для приятного вечера без больших амбиций по прибыли подойдёт выпечка. Для дела с сильной историей и широким охватом краудфандинг обычно приносит больше. Для конкретной цели со сторонниками, охотно покупающими билеты, лотерея часто остаётся лучшим балансом усилий, отдачи и доверия."),
        ],
        "dicas": [
            "Ни один способ не исключает остальные: многие школы совмещают лотерею с продажей выпечки на одном мероприятии, удваивая шансы собрать деньги без удвоения труда.",
            "Всегда начинайте с цели (сколько нужно собрать) и выбирайте способ по срокам и имеющейся поддержке — никогда наоборот.",
            "Какой бы способ вы ни выбрали, ведите учёт собранного и потраченного: только так можно отчитаться цифрами, а не только словом организатора.",
        ],
        "fim": FIM["ru"],
    },
    "tr": {
        "titulo": "Çekiliş mi, başka bağış toplama yolu mu?",
        "intro": "Okul, dernek ya da takım için para toplamanın yolunu seçmeden önce, numaralı bir çekilişi kek satışı, kitle fonlaması (crowdfunding) ya da ek üyelik aidatıyla karşılaştırmakta fayda var. Her yöntem kendi emeğini ister, farklı getiri sağlar ve farklı şekilde hesap verilir — bu rehber hiçbirini küçümsemeden seçim yapmaya yardımcı olur.",
        "passos": [
            ("Organizasyon ne kadar emek ister", "Kek satışı tek bir günde yapılır, uzun hazırlık gerektirmez. Ek aidat en az emeği gerektirir — üyeleri bilgilendirmek yeterlidir. Kitle fonlaması iyi bir hikâye ve haftalarca süren tanıtım ister. Çekiliş ortadadır: biletleri basmak hızlıdır, ama satmak birkaç satıcıya bölünmüş zaman alır."),
            ("Gerçekte ne kadar kazandırır", "Ek aidat tam olarak kararlaştırılanı getirir. Kek satışı genelde az getirir, tek güne sınırlıdır. Kitle fonlaması çok ya da neredeyse hiç getirmeyebilir — hikâyenin doğru kişilere ulaşmasına bağlıdır. Çekilişin getirisi daha tahmin edilebilir: bilet fiyatı çarpı baskı sayısı, eksi ödül maliyeti."),
            ("Başlamak için ne gerekir", "Ek aidat sadece yönetim kurulu kararı gerektirir. Kek için pişiren biri ve hareketli bir yerde masa gerekir. Kitle fonlaması bir platform ve iyi yazılmış bir kampanya gerektirir. Çekiliş ödüller, tekrarsız numaralı biletler ve çoğu yerde belediyeden izin gerekip gerekmediğinin kontrolünü gerektirir."),
            ("Sonunda nasıl hesap verilir", "Aidat ve kek, az parayla kafadan hesaplanabilir. Kitle fonlaması toplanan tutarı platformda gerçek zamanlı gösterir. Çekilişin avantajı doğrulanabilir bir çekilmedir: herkese açık bir çekiliş koduyla herkes hesaplamayı tekrarlayıp kazanan numarayı doğrulayabilir, sadece düzenleyicinin sözüne güvenmeden."),
            ("Her yöntem ne zaman daha mantıklı", "Küçük, tahmin edilebilir bir masraf için ek aidat yeterlidir. Büyük kâr hedefi olmayan keyifli bir öğleden sonra için kek satışı iyi çalışır. Güçlü bir hikâyesi ve geniş erişimi olan bir amaç için kitle fonlaması genelde daha çok getirir. Bilet almaktan keyif alan destekçilerle somut bir hedef için çekiliş, emek, getiri ve güven arasında genelde en iyi dengedir."),
        ],
        "dicas": [
            "Hiçbir yöntem diğerlerini dışlamaz: birçok okul aynı etkinlikte çekiliş ile kek satışını birleştirerek işi ikiye katlamadan toplama şansını ikiye katlar.",
            "Her zaman hedeften başlayın (ne kadar toplanması gerektiği) ve yöntemi süreye ve sahip olduğunuz desteğe göre seçin — asla tersini yapmayın.",
            "Hangi yöntemi seçerseniz seçin, toplananı ve harcananı kaydedin: hesap vermeyi sadece düzenleyicinin sözüyle değil, sayılarla mümkün kılan budur.",
        ],
        "fim": FIM["tr"],
    },
    "zh": {
        "titulo": "抽奖还是别的筹款方式？",
        "intro": "在为学校、协会或球队决定用哪种方式筹款之前，不妨比较一下编号抽奖、义卖蛋糕、众筹和额外会费这几种方法：各自所需的精力、能带来的收益、以及事后如何交代账目都不一样——这篇指南帮你在不贬低任何一种的前提下做出选择。",
        "passos": [
            ("组织起来要花多少精力", "义卖蛋糕只需一天，不用长时间准备。额外会费最省事，只需通知会员即可。众筹需要一个好故事，并持续数周地宣传推广。抽奖介于两者之间：印制票券很快，但靠几个人分头去卖却要花时间。"),
            ("实际能筹到多少钱", "额外会费正好是大家已经说好要交的数目，不多不少。义卖蛋糕通常收入有限，只限一天。众筹可能筹到很多，也可能几乎没有——要看故事是否打动了对的人。抽奖的回报比较可预测：票价乘以印量，再减去奖品成本。"),
            ("起步需要准备什么", "额外会费只需理事会做个决定。蛋糕需要有人会做，还要一张在人多处摆摊的桌子。众筹需要一个平台和一份写得好的宣传文案。抽奖需要奖品、不重复编号的票券，很多地方还要先向市政当局确认是否需要许可。"),
            ("最后怎么交代账目", "会费和蛋糕的账目用小钱凭记忆就能说清楚。众筹能在平台上实时显示已筹到的金额，任何人都看得到。抽奖的优势在于开奖过程可核实：只要有公开抽奖码，任何人都能重算一遍并核对中奖号码，而不必只信组织者的一面之词。"),
            ("什么时候用哪种方式最合适", "开支小又可预测时，额外会费就够了。不图大赚、只求聚会愉快的下午，蛋糕义卖很合适。有感人故事、能触及更广人群的事业，众筹往往收效更大。目标明确、又有乐于买票支持者的场合，抽奖通常最能平衡精力、收益与信任。"),
        ],
        "dicas": [
            "各种方式并不互斥：很多学校会在同一场活动里既办抽奖又办蛋糕义卖，让筹款机会翻倍，却不用把工作量也翻倍。",
            "先确定目标（需要筹多少钱），再按时间和已有的支持者来选方法——而不是反过来。",
            "不管选哪种方式，都要记录筹到和花掉的每一笔钱：这样才能用数字交代账目，而不只是组织者的一句话。",
        ],
        "fim": FIM["zh"],
    },
    "ja": {
        "titulo": "くじ引きか、それとも別の募金方法か？",
        "intro": "学校や団体、チームのために資金を集める方法を選ぶ前に、番号付きのくじ引きと、お菓子の販売、クラウドファンディング、臨時の会費とを比較してみる価値があります。それぞれ必要な手間も、得られる見返りも、報告の仕方も異なります——このガイドは、どれも悪く言うことなく選ぶ手助けをします。",
        "passos": [
            ("準備にどれくらい手間がかかるか", "お菓子の販売は一日だけで、長い準備はいりません。臨時会費が最も手間がかからず、会員に知らせるだけで済みます。クラウドファンディングには良い物語と数週間の継続的な宣伝が必要です。くじ引きはその中間で、券の印刷は早いものの、売るのには複数の販売担当者に分けても時間がかかります。"),
            ("実際にどれくらい集まるか", "臨時会費は決めた額がそのまま集まります。お菓子の販売は一日限りのため、たいてい少額です。クラウドファンディングは物語が適切な人に届くかどうかで、大きく集まることも、ほとんど集まらないこともあります。くじ引きは券の値段に発行数を掛け、賞品の費用を引くことで見込みを立てやすい方法です。"),
            ("始めるのに何が必要か", "臨時会費は役員会の決定だけで済みます。お菓子には作る人と人通りの多い場所の机が必要です。クラウドファンディングにはプラットフォームとよく書かれたキャンペーンが必要です。くじ引きには賞品、重複のない番号付きの券、そして多くの地域では許可が必要かどうかの市区町村への確認が必要です。"),
            ("最後にどう報告するか", "会費やお菓子の収支は、金額が小さいので頭の中でも把握できます。クラウドファンディングは集まった金額をプラットフォーム上でリアルタイムに表示します。くじ引きには検証可能な抽選という利点があり、抽選の公開コードがあれば誰でも計算をやり直して当選番号を確認でき、主催者の言葉だけに頼る必要がありません。"),
            ("それぞれの方法が最も意味を持つとき", "少額で予測しやすい出費には臨時会費で十分です。大きな利益を狙わない和やかな午後にはお菓子の販売が向いています。強い物語と広い反響を持つ目的にはクラウドファンディングのほうが多く集まる傾向があります。券を喜んで買ってくれる支持者がいる具体的な目標には、くじ引きが手間・見返り・信頼のバランスとして最も良い場合が多いです。"),
        ],
        "dicas": [
            "どの方法も他を排除しません。多くの学校は同じイベントでくじ引きとお菓子の販売を組み合わせ、手間を倍にせずに集金の機会を倍にしています。",
            "常に目標（いくら集める必要があるか）から始め、期限と支援者に合わせて方法を選びましょう——逆ではいけません。",
            "どの方法を選んでも、集めたお金と使ったお金は記録しておきましょう。それが主催者の言葉だけでなく、数字で報告できる理由になります。",
        ],
        "fim": FIM["ja"],
    },
    "ko": {
        "titulo": "추첨 행사일까, 다른 모금 방법일까?",
        "intro": "학교나 단체, 팀을 위해 돈을 모으는 방법을 정하기 전에, 번호가 매겨진 추첨권을 빵 판매, 크라우드펀딩, 추가 회비와 비교해 볼 가치가 있습니다. 각 방법은 들어가는 수고도, 돌아오는 금액도, 결산하는 방식도 서로 다릅니다 — 이 가이드는 어느 쪽도 깎아내리지 않고 선택하도록 돕습니다.",
        "passos": [
            ("준비하는 데 얼마나 수고가 드는가", "빵 판매는 하루 만에 끝나며 긴 준비가 필요 없습니다. 추가 회비는 수고가 가장 적어 회원들에게 알리기만 하면 됩니다. 크라우드펀딩은 좋은 이야기와 몇 주간의 지속적인 홍보가 필요합니다. 추첨 행사는 그 중간으로, 응모권 인쇄는 빠르지만 여러 판매자가 나눠 팔아야 해서 시간이 걸립니다."),
            ("실제로 얼마나 모이는가", "추가 회비는 정해진 금액만큼만 정확히 모입니다. 빵 판매는 하루로 제한되어 보통 적게 모입니다. 크라우드펀딩은 이야기가 적절한 사람들에게 닿느냐에 따라 많이 모일 수도, 거의 안 모일 수도 있습니다. 추첨 행사는 더 예측 가능한데, 응모권 가격에 발행 수를 곱하고 경품 비용을 뺀 값입니다."),
            ("시작하는 데 무엇이 필요한가", "추가 회비는 임원회 결정만 있으면 됩니다. 빵은 구울 사람과 사람 많은 곳의 탁자가 필요합니다. 크라우드펀딩은 플랫폼과 잘 쓰인 캠페인이 필요합니다. 추첨 행사는 경품, 중복 없이 번호가 매겨진 응모권, 그리고 많은 곳에서 허가가 필요한지 지자체에 확인하는 절차가 필요합니다."),
            ("끝난 뒤 어떻게 결산하는가", "회비와 빵 판매는 적은 금액이라 기억만으로도 정산할 수 있습니다. 크라우드펀딩은 모인 금액을 플랫폼에서 실시간으로 보여줍니다. 추첨 행사는 검증 가능한 추첨이라는 장점이 있어, 추첨 공개 코드만 있으면 누구나 계산을 다시 해 당첨 번호를 확인할 수 있고, 주최자의 말만 믿을 필요가 없습니다."),
            ("각 방법이 가장 적합한 때는 언제인가", "작고 예측 가능한 지출에는 추가 회비로 충분합니다. 큰 수익을 노리지 않는 즐거운 오후에는 빵 판매가 잘 맞습니다. 강한 사연과 넓은 반향이 있는 목적에는 크라우드펀딩이 보통 더 많이 모입니다. 기꺼이 응모권을 사 줄 지지자가 있는 구체적인 목표에는 추첨 행사가 수고, 수익, 신뢰 사이의 균형이 가장 좋을 때가 많습니다."),
        ],
        "dicas": [
            "어느 방법도 다른 방법을 배제하지 않습니다. 많은 학교가 같은 행사에서 추첨과 빵 판매를 함께 열어, 일은 두 배로 늘리지 않으면서 모금 기회를 두 배로 늘립니다.",
            "항상 목표(얼마를 모아야 하는지)에서 시작해서 기한과 가진 지지자에 맞춰 방법을 고르세요 — 절대 거꾸로 하지 마세요.",
            "어떤 방법을 고르든, 모은 돈과 쓴 돈을 기록해 두세요. 그래야 주최자의 말뿐 아니라 숫자로도 결산할 수 있습니다.",
        ],
        "fim": FIM["ko"],
    },
    "hi": {
        "titulo": "रैफ़ल या धन जुटाने का कोई और तरीका?",
        "intro": "स्कूल, संस्था या टीम के लिए पैसे जुटाने का तरीका चुनने से पहले, एक क्रमांकित रैफ़ल की तुलना केक बिक्री, क्राउडफंडिंग और अतिरिक्त सदस्यता शुल्क से करना उचित है। हर तरीके में अलग मेहनत लगती है, अलग रिटर्न मिलता है, और अलग तरह से हिसाब देना पड़ता है — यह गाइड किसी को भी कमतर आँके बिना चुनने में मदद करता है।",
        "passos": [
            ("आयोजन में कितनी मेहनत लगती है", "केक बिक्री एक ही दिन में हो जाती है, लंबी तैयारी की ज़रूरत नहीं। अतिरिक्त शुल्क में सबसे कम मेहनत लगती है — बस सदस्यों को बताना होता है। क्राउडफंडिंग के लिए एक अच्छी कहानी और हफ़्तों का लगातार प्रचार चाहिए। रैफ़ल बीच में आती है: टिकट छापना तेज़ है, पर बेचना कई विक्रेताओं में बँटा हुआ समय लेता है।"),
            ("वास्तव में कितना मिल सकता है", "अतिरिक्त शुल्क में ठीक उतना ही मिलता है जितना तय हुआ था। केक बिक्री से अक्सर कम मिलता है, क्योंकि यह एक ही दिन तक सीमित है। क्राउडफंडिंग से बहुत ज़्यादा या लगभग कुछ भी नहीं मिल सकता — यह इस पर निर्भर करता है कि कहानी सही लोगों तक पहुँचती है या नहीं। रैफ़ल का रिटर्न अधिक अनुमानित है: टिकट की कीमत गुणा छपाई, घटा इनामों की लागत।"),
            ("शुरू करने के लिए क्या चाहिए", "अतिरिक्त शुल्क के लिए बस समिति का फैसला चाहिए। केक के लिए किसी के पकाने और भीड़भाड़ वाली जगह में एक मेज़ चाहिए। क्राउडफंडिंग के लिए एक मंच और अच्छे से लिखा अभियान चाहिए। रैफ़ल के लिए इनाम, बिना दोहराव वाले क्रमांकित टिकट, और अक्सर नगर निकाय से यह जाँच चाहिए कि अनुमति ज़रूरी है या नहीं।"),
            ("अंत में हिसाब कैसे दिया जाता है", "शुल्क और केक का हिसाब थोड़े पैसों के साथ याद से दिया जा सकता है। क्राउडफंडिंग मंच पर जुटाई गई राशि को वास्तविक समय में दिखाता है। रैफ़ल में एक जाँचने-योग्य ड्रॉ का फ़ायदा है: ड्रॉ के एक सार्वजनिक कोड के साथ कोई भी गणना दोहराकर जीतने वाला नंबर पुष्टि कर सकता है, बिना केवल आयोजक की बात पर भरोसा किए।"),
            ("हर तरीका कब सबसे अधिक मायने रखता है", "छोटे, अनुमानित खर्च के लिए अतिरिक्त शुल्क काफ़ी है। बिना बड़े मुनाफ़े की चाह वाली सुखद शाम के लिए केक बिक्री ठीक रहती है। मज़बूत कहानी और व्यापक पहुँच वाले उद्देश्य के लिए क्राउडफंडिंग अक्सर ज़्यादा जुटाती है। टिकट खुशी-खुशी खरीदने वाले समर्थकों के साथ एक ठोस लक्ष्य के लिए, रैफ़ल अक्सर मेहनत, रिटर्न और भरोसे के बीच सबसे अच्छा संतुलन होती है।"),
        ],
        "dicas": [
            "कोई भी तरीका बाकियों को खारिज नहीं करता: कई स्कूल एक ही आयोजन में रैफ़ल और केक बिक्री दोनों करते हैं, जिससे काम दोगुना किए बिना जुटाने के मौके दोगुने हो जाते हैं।",
            "हमेशा लक्ष्य से शुरू करें (कितना जुटाना है) और समय-सीमा व मौजूद समर्थकों के हिसाब से तरीका चुनें — कभी उल्टा नहीं।",
            "जो भी तरीका चुनें, जुटाई और खर्च की गई राशि का रिकॉर्ड रखें: यही संख्याओं से हिसाब देना संभव बनाता है, सिर्फ़ आयोजक की बात से नहीं।",
        ],
        "fim": FIM["hi"],
    },
    "ca": {
        "titulo": "Rifa o una altra manera de recaptar fons?",
        "intro": "Abans de triar com recaptar diners per a l'escola, l'associació o l'equip, val la pena comparar una rifa numerada amb una venda de pastissos, un micromecenatge (crowdfunding) o una quota extra als socis. Cada mètode exigeix el seu propi esforç, rendeix de manera diferent i es justifica de manera diferent — aquesta guia ajuda a triar sense menysprear-ne cap.",
        "passos": [
            ("Quanta feina dona organitzar-ho", "La venda de pastissos es fa en un sol dia, sense preparació llarga. La quota extra és la que dona menys feina: només cal avisar els socis. El micromecenatge demana una bona història i promoció constant durant setmanes. La rifa queda al mig: imprimir les butlletes és ràpid, però vendre-les porta a porta porta temps, repartit entre diversos venedors."),
            ("Quant pot arribar a rendir", "La quota extra rendeix exactament el que s'ha acordat. La venda de pastissos sol rendir poc, limitada a un dia. El micromecenatge pot rendir molt o gairebé res, segons si la història arriba a les persones adequades. La rifa té un rendiment més previsible: preu de la butlleta per tirada, menys el cost dels premis."),
            ("Què cal per començar", "La quota extra només necessita una decisió de la junta. Els pastissos necessiten algú que cuini i una taula en un lloc amb moviment. El micromecenatge necessita una plataforma i una campanya ben escrita. La rifa necessita premis, butlletes numerades sense repetir cap número i, sovint, comprovar a l'ajuntament si cal una llicència."),
            ("Com es retre comptes al final", "Les quotes i els pastissos es justifiquen de memòria, amb pocs diners en joc. El micromecenatge mostra l'import recaptat en temps real a la plataforma. La rifa té l'avantatge d'un sorteig verificable: amb un codi públic del sorteig, qualsevol pot repetir el càlcul i confirmar el número guanyador, sense haver de confiar només en la paraula de qui organitza."),
            ("Quan té més sentit cada mètode", "Per a una despesa petita i previsible, la quota extra ja serveix. Per a una tarda agradable sense gaire ambició de guany, els pastissos funcionen bé. Per a una causa amb una història forta i abast ampli, el micromecenatge sol rendir més. Per a un objectiu concret amb seguidors que compren butlletes de gust, la rifa sol ser el millor equilibri entre esforç, rendiment i confiança."),
        ],
        "dicas": [
            "Cap mètode n'exclou cap altre: moltes escoles combinen una rifa amb una venda de pastissos al mateix esdeveniment, duplicant les oportunitats de recaptar sense duplicar la feina.",
            "Comenceu sempre per l'objectiu (quant cal recaptar) i trieu el mètode segons el termini i els suports que tingueu, mai al revés.",
            "Sigui quin sigui el mètode, porteu un registre del que s'ha recaptat i gastat: és el que permet retre comptes amb xifres, no només amb la paraula de qui organitza.",
        ],
        "fim": FIM["ca"],
    },
    "uk": {
        "titulo": "Лотерея чи інший спосіб зібрати кошти?",
        "intro": "Перш ніж обрати, як зібрати гроші для школи, об'єднання чи команди, варто порівняти нумеровану лотерею з продажем випічки, краудфандингом або додатковим членським внеском. Кожен спосіб вимагає своїх зусиль, по-різному окупається і по-різному звітується — цей гід допомагає обрати, не применшуючи жодного з них.",
        "passos": [
            ("Скільки праці потребує організація", "Продаж випічки відбувається за один день, без тривалої підготовки. Додатковий внесок вимагає найменше праці — достатньо повідомити членів. Краудфандинг потребує гарної історії й постійної реклами протягом тижнів. Лотерея — посередині: друк квитків швидкий, але продаж забирає час, розподілений між кількома продавцями."),
            ("Скільки це реально приносить", "Додатковий внесок приносить рівно те, про що домовилися. Продаж випічки зазвичай приносить небагато, обмежений одним днем. Краудфандинг може принести багато або майже нічого — залежить від того, чи історія дійде до потрібних людей. У лотереї віддача передбачуваніша: ціна квитка помножена на наклад, мінус вартість призів."),
            ("Що потрібно для старту", "Додатковий внесок потребує лише рішення правління. Для випічки потрібен той, хто пече, і стіл у людному місці. Краудфандинг потребує платформи й добре написаної кампанії. Лотерея потребує призів, нумерованих квитків без повторів і часто перевірки в міській раді, чи потрібен дозвіл."),
            ("Як потім звітувати про гроші", "Внески та випічку легко облікувати в пам'яті, з невеликими сумами. Краудфандинг показує зібрану суму в реальному часі на платформі. Перевага лотереї — у перевірюваному розіграші: маючи публічний код розіграшу, будь-хто може повторити обчислення й підтвердити виграшний номер, не покладаючись лише на слово організатора."),
            ("Коли кожен спосіб має найбільше сенсу", "Для невеликої, передбачуваної витрати вистачить додаткового внеску. Для приємного вечора без великих амбіцій щодо прибутку підійде випічка. Для справи з сильною історією й широким охопленням краудфандинг зазвичай приносить більше. Для конкретної мети з прихильниками, які охоче купують квитки, лотерея часто лишається найкращим балансом зусиль, віддачі й довіри."),
        ],
        "dicas": [
            "Жоден спосіб не виключає інших: багато шкіл поєднують лотерею з продажем випічки на тому самому заході, подвоюючи шанси зібрати кошти без подвоєння праці.",
            "Завжди починайте з мети (скільки потрібно зібрати) і обирайте спосіб залежно від строку та наявної підтримки — ніколи навпаки.",
            "Яким би не був спосіб, ведіть облік зібраного й витраченого: лише так можна звітувати цифрами, а не тільки словом організатора.",
        ],
        "fim": FIM["uk"],
    },
    "id": {
        "titulo": "Undian atau cara lain menggalang dana?",
        "intro": "Sebelum memilih cara menggalang dana untuk sekolah, organisasi, atau tim, ada baiknya membandingkan undian bernomor dengan penjualan kue, crowdfunding, atau iuran tambahan anggota. Setiap cara membutuhkan usaha yang berbeda, memberi hasil yang berbeda, dan dipertanggungjawabkan dengan cara yang berbeda pula — panduan ini membantu memilih tanpa merendahkan salah satunya.",
        "passos": [
            ("Berapa banyak usaha yang dibutuhkan untuk mengatur", "Penjualan kue berlangsung dalam satu hari saja, tanpa persiapan panjang. Iuran tambahan paling sedikit usahanya — cukup memberi tahu anggota. Crowdfunding membutuhkan cerita yang bagus dan promosi terus-menerus selama berminggu-minggu. Undian berada di tengah: mencetak tiket cepat, tetapi menjualnya memakan waktu, terbagi di antara beberapa penjual."),
            ("Berapa banyak yang sebenarnya bisa dihasilkan", "Iuran tambahan menghasilkan persis sejumlah yang sudah disepakati. Penjualan kue biasanya menghasilkan sedikit, karena terbatas pada satu hari. Crowdfunding bisa menghasilkan banyak atau hampir tidak sama sekali — tergantung apakah ceritanya sampai ke orang yang tepat. Undian memiliki hasil yang lebih dapat diprediksi: harga tiket dikali jumlah cetak, dikurangi biaya hadiah."),
            ("Apa yang dibutuhkan untuk memulai", "Iuran tambahan hanya membutuhkan keputusan pengurus. Kue membutuhkan seseorang yang memasak dan meja di tempat yang ramai. Crowdfunding membutuhkan platform dan kampanye yang ditulis dengan baik. Undian membutuhkan hadiah, tiket bernomor tanpa pengulangan, dan sering kali pemeriksaan ke pemerintah setempat apakah izin diperlukan."),
            ("Bagaimana mempertanggungjawabkan uangnya nanti", "Iuran dan kue mudah dihitung dari ingatan, dengan uang yang tidak banyak. Crowdfunding menampilkan jumlah yang terkumpul secara real-time di platform. Undian memiliki keunggulan pengundian yang dapat diverifikasi: dengan kode publik undian, siapa pun bisa mengulang perhitungan dan memastikan nomor pemenang, tanpa hanya mengandalkan kata-kata penyelenggara."),
            ("Kapan masing-masing cara paling masuk akal", "Untuk pengeluaran kecil yang dapat diprediksi, iuran tambahan sudah cukup. Untuk sore yang menyenangkan tanpa ambisi besar untuk untung, penjualan kue cocok. Untuk tujuan dengan cerita yang kuat dan jangkauan luas, crowdfunding biasanya menghasilkan lebih banyak. Untuk tujuan konkret dengan pendukung yang senang membeli tiket, undian sering menjadi keseimbangan terbaik antara usaha, hasil, dan kepercayaan."),
        ],
        "dicas": [
            "Tidak ada cara yang menyingkirkan cara lain: banyak sekolah menggabungkan undian dengan penjualan kue pada acara yang sama, menggandakan peluang menggalang dana tanpa menggandakan pekerjaan.",
            "Mulailah selalu dari tujuan (berapa yang perlu dikumpulkan) dan pilih caranya sesuai tenggat waktu serta dukungan yang dimiliki — jangan pernah sebaliknya.",
            "Apa pun cara yang dipilih, catatlah apa yang terkumpul dan dibelanjakan: itulah yang memungkinkan pertanggungjawaban dengan angka, bukan hanya kata-kata penyelenggara.",
        ],
        "fim": FIM["id"],
    },
    "vi": {
        "titulo": "Bốc thăm hay cách gây quỹ khác?",
        "intro": "Trước khi chọn cách gây quỹ cho trường học, hội đoàn hay đội nhóm, nên so sánh một đợt bốc thăm có đánh số với việc bán bánh, gây quỹ cộng đồng (crowdfunding) hoặc một khoản phí thành viên thêm. Mỗi cách đòi hỏi công sức riêng, mang lại lợi nhuận khác nhau và được báo cáo theo cách khác nhau — hướng dẫn này giúp bạn chọn mà không hạ thấp cách nào.",
        "passos": [
            ("Tổ chức tốn bao nhiêu công sức", "Bán bánh chỉ diễn ra trong một ngày, không cần chuẩn bị lâu. Phí thêm tốn ít công sức nhất — chỉ cần thông báo cho thành viên. Gây quỹ cộng đồng cần một câu chuyện hay và quảng bá liên tục trong nhiều tuần. Bốc thăm nằm ở giữa: in vé rất nhanh, nhưng bán vé mất thời gian, chia cho nhiều người bán."),
            ("Thực sự có thể thu được bao nhiêu", "Phí thêm thu đúng số tiền đã thỏa thuận. Bán bánh thường thu được ít, vì chỉ giới hạn trong một ngày. Gây quỹ cộng đồng có thể thu được nhiều hoặc gần như không có gì — tùy câu chuyện có đến được đúng người hay không. Bốc thăm có lợi nhuận dễ dự đoán hơn: giá vé nhân với số lượng in, trừ chi phí giải thưởng."),
            ("Cần gì để bắt đầu", "Phí thêm chỉ cần quyết định của ban điều hành. Bánh cần người làm bếp và một bàn ở nơi đông người qua lại. Gây quỹ cộng đồng cần một nền tảng và một chiến dịch viết tốt. Bốc thăm cần giải thưởng, vé đánh số không trùng lặp và thường cần kiểm tra với chính quyền địa phương xem có cần giấy phép không."),
            ("Cuối cùng báo cáo số tiền thế nào", "Phí và bánh có thể tính nhẩm vì số tiền không lớn. Gây quỹ cộng đồng hiển thị số tiền thu được theo thời gian thực trên nền tảng. Bốc thăm có lợi thế của một lần quay có thể kiểm chứng: với một mã bốc thăm công khai, ai cũng có thể tính lại và xác nhận số trúng thưởng, mà không chỉ tin vào lời của người tổ chức."),
            ("Khi nào mỗi cách hợp lý nhất", "Với một khoản chi nhỏ, dễ dự đoán, phí thêm là đủ. Với một buổi chiều vui vẻ không tham vọng lợi nhuận lớn, bán bánh phù hợp. Với một mục đích có câu chuyện mạnh và sức lan tỏa rộng, gây quỹ cộng đồng thường thu được nhiều hơn. Với một mục tiêu cụ thể cùng những người ủng hộ sẵn lòng mua vé, bốc thăm thường là sự cân bằng tốt nhất giữa công sức, lợi nhuận và niềm tin."),
        ],
        "dicas": [
            "Không cách nào loại trừ cách nào: nhiều trường kết hợp bốc thăm với bán bánh trong cùng một sự kiện, nhân đôi cơ hội gây quỹ mà không nhân đôi công sức.",
            "Luôn bắt đầu từ mục tiêu (cần gây quỹ bao nhiêu) rồi chọn cách theo thời hạn và những người ủng hộ đang có — không bao giờ làm ngược lại.",
            "Dù chọn cách nào, hãy ghi lại số tiền thu được và đã chi: đó là cách để báo cáo bằng con số, chứ không chỉ bằng lời của người tổ chức.",
        ],
        "fim": FIM["vi"],
    },
}
