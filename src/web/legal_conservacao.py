"""O que a Política de privacidade diz sobre quanto tempo se guarda cada coisa, as cópias de segurança e a ligação ao drand (issue #382).

`textos_legais` põe, depois de «Base legal e conservação», a secção «Prazos e cópias de segurança» e, a seguir, a do drand. Os números não se escrevem
no texto: vêm do código que apaga (`_valores`), por isso mudar um prazo muda a política. `TABELAS` diz que parágrafo explica cada tabela da base e o prazo
que lá tem de estar: uma tabela nova sem linha aqui falha em `tests/test_web_conservacao.py`, que confere tudo nas 22 línguas. O parágrafo das partilhas só
aparece com base de dados externa (sem ela não existem) e o das cópias só com elas ligadas (`copia.ativa`). Texto provisório como o resto: sem revisão nativa
nem jurídica; diz só o que o código faz, e em caso de divergência vale o português.
"""
from __future__ import annotations

from datetime import date, timedelta
from functools import lru_cache

from core import i18n

from . import auditoria, chaves_api, config, copia, guardados_codigo, metricas, partilhas

_DIA = 86400
# tabela -> (o parágrafo que a explica, o marcador do prazo; None = sem prazo, e o parágrafo di-lo). `None` em vez do par: não tem nada dos visitantes
TABELAS: dict[str, tuple[str, str | None] | None] = {
    "comentarios": ("comentarios", None),
    "guardados_codigo": ("guardados", "guardados"),
    "partilhas": ("partilhas", "partilhas"),
    "api_pedidos": ("pedidos", "pedidos"),
    "api_levantamentos": ("pedidos", "pedidos"),             # apaga-se com o pedido
    "auditoria": ("pedidos", "registo"),                     # o detalhe de um pedido aprovado leva o nome de quem o fez
    "api_chaves": ("pedidos", None),
    "api_uso": ("pedidos", None),
    "eventos": ("estatisticas", "eventos"),
    "pedidos": ("estatisticas", "tecnicas"),
    "sistema": ("estatisticas", "tecnicas"),
    "historico_diario": ("estatisticas", None),
    "objetivos": None,                                       # as metas do dono
    "seo_textos_bd": None,                                   # os textos de SEO do dono
    "relatorios": None,                                      # que envios já se fizeram
    "alertas": None,
}


@lru_cache(maxsize=1)
def semanas_na_copia() -> int:
    """Quantas semanas, no máximo, passam até uma cópia semanal ser substituída. Mede-se em `copia.posicao` em vez de se supor `copia.POSICOES`: a
    semana do ano recomeça em janeiro, e na passagem de ano algumas posições ficam mais tempo por substituir."""
    segunda, ultima, maximo = date(2024, 1, 1), {}, 0
    for _ in range(28 * 53):                                 # 28 anos: o calendário das semanas repete-se
        posicao = copia.posicao(segunda)
        if posicao in ultima:
            maximo = max(maximo, (segunda - ultima[posicao]).days // 7)
        ultima[posicao] = segunda
        segunda += timedelta(weeks=1)
    return maximo


def _valores(lingua: str) -> dict:
    return {
        "guardados": guardados_codigo.DIAS, "partilhas": partilhas.DIAS, "pedidos": chaves_api.DIAS_PEDIDO, "registo": auditoria.RETENCAO_S // _DIA,
        "eventos": metricas.RETENCAO_EVENTOS_S // _DIA, "tecnicas": metricas.RETENCAO_SISTEMA_S // _DIA, "semanas": semanas_na_copia(),
        "botao": i18n.traduzir("web_sorteio_drand", lingua), "meus": i18n.traduzir("web_guardados_titulo", lingua),
    }


TEXTOS: dict[str, dict[str, str]] = {
    "pt": {
        "titulo": "Prazos e cópias de segurança",
        "comentarios": "Comentários: não têm prazo; ficam guardados até o responsável do site os apagar.",
        "guardados": "Códigos de «{meus}» (as opções e o nome que deu ao guardado): {guardados} dias depois de criar o código.",
        "partilhas": "Desenhos e preçários partilhados por ligação: {partilhas} dias depois da última vez que alguém abriu a ligação.",
        "pedidos": "Pedidos de chave da API (o nome que escreveu): {pedidos} dias depois do pedido. Se for aprovado, o nome fica também {registo} dias no registo de ações do responsável do site; e, quando levantar a chave, o nome e a quantidade de números gerados em cada dia ficam com ela, sem prazo.",
        "expirados": "O que passa do prazo deixa de funcionar e apaga-se da base de dados na vez seguinte em que alguém criar outro do mesmo tipo.",
        "estatisticas": "Estatísticas: cada registo dura {eventos} dias e as medições técnicas do servidor {tecnicas} dias. De cada dia fica um resumo só com totais, sem prazo.",
        "copias": "Cópias de segurança: uma vez por semana copiamos os comentários, os códigos, os desenhos e preçários partilhados, os pedidos e os nomes das chaves da API, o registo de ações e os resumos diários. O que for apagado ou passar do prazo sai da base de dados, mas pode continuar numa dessas cópias até {semanas} semanas, até outra cópia semanal a substituir. O responsável do site pode também fazer uma cópia à mão, que fica até ele fazer outra.",
        "drand_titulo": "Sorteio com o drand",
        "drand": "Na página do sorteio, o botão «{botao}» liga o seu browser diretamente a api.drand.sh, um serviço externo, que por isso recebe o seu endereço IP. Só acontece quando carrega no botão, e não lhe enviamos nada do seu sorteio. Em alternativa, pode escrever o código à mão.",
    },
    "en": {
        "titulo": "Retention periods and backups",
        "comentarios": "Comments: no time limit; they are kept until the site owner deletes them.",
        "guardados": "“{meus}” codes (the options and the name you gave the saved item): {guardados} days after the code is created.",
        "partilhas": "Designs and price lists shared by link: {partilhas} days after the last time someone opened the link.",
        "pedidos": "API key requests (the name you wrote): {pedidos} days after the request. If it is approved, the name also stays {registo} days in the site owner's action log; and, once you collect the key, the name and the quantity of numbers generated each day stay with it, with no time limit.",
        "expirados": "Whatever passes its time limit stops working and is deleted from the database the next time someone creates another one of the same kind.",
        "estatisticas": "Statistics: each record lasts {eventos} days and the server's technical measurements {tecnicas} days. For each day we keep a summary with totals only, with no time limit.",
        "copias": "Backups: once a week we copy the comments, the codes, the shared designs and price lists, the API key requests and key names, the action log and the daily summaries. Whatever is deleted or passes its time limit leaves the database, but may remain in one of those copies for up to {semanas} weeks, until another weekly copy replaces it. The site owner can also make a copy by hand, which stays until they make another.",
        "drand_titulo": "Draws with drand",
        "drand": "On the draw page, the “{botao}” button connects your browser directly to api.drand.sh, an external service, which therefore receives your IP address. This only happens when you press the button, and we send it nothing about your draw. Alternatively, you can type the code by hand.",
    },
    "es": {
        "titulo": "Plazos y copias de seguridad",
        "comentarios": "Comentarios: no tienen plazo; se guardan hasta que el responsable del sitio los borre.",
        "guardados": "Códigos de «{meus}» (las opciones y el nombre que dio al guardado): {guardados} días después de crear el código.",
        "partilhas": "Diseños y listas de precios compartidos por enlace: {partilhas} días después de la última vez que alguien abrió el enlace.",
        "pedidos": "Solicitudes de clave de la API (el nombre que escribió): {pedidos} días después de la solicitud. Si se aprueba, el nombre queda también {registo} días en el registro de acciones del responsable del sitio; y, cuando recoja la clave, el nombre y la cantidad de números generados cada día quedan con ella, sin plazo.",
        "expirados": "Lo que supera el plazo deja de funcionar y se borra de la base de datos la siguiente vez que alguien cree otro del mismo tipo.",
        "estatisticas": "Estadísticas: cada registro dura {eventos} días y las mediciones técnicas del servidor {tecnicas} días. De cada día queda un resumen solo con totales, sin plazo.",
        "copias": "Copias de seguridad: una vez por semana copiamos los comentarios, los códigos, los diseños y listas de precios compartidos, las solicitudes y los nombres de las claves de la API, el registro de acciones y los resúmenes diarios. Lo que se borre o supere el plazo sale de la base de datos, pero puede seguir en una de esas copias hasta {semanas} semanas, hasta que otra copia semanal la sustituya. El responsable del sitio también puede hacer una copia a mano, que se queda hasta que haga otra.",
        "drand_titulo": "Sorteo con drand",
        "drand": "En la página del sorteo, el botón «{botao}» conecta su navegador directamente con api.drand.sh, un servicio externo, que por eso recibe su dirección IP. Solo ocurre cuando pulsa el botón, y no le enviamos nada de su sorteo. Como alternativa, puede escribir el código a mano.",
    },
    "fr": {
        "titulo": "Durées de conservation et sauvegardes",
        "comentarios": "Commentaires : sans durée limite ; ils sont conservés jusqu'à ce que le responsable du site les supprime.",
        "guardados": "Codes de « {meus} » (les options et le nom que vous avez donné) : {guardados} jours après la création du code.",
        "partilhas": "Dessins et tarifs partagés par lien : {partilhas} jours après la dernière ouverture du lien.",
        "pedidos": "Demandes de clé d'API (le nom que vous avez écrit) : {pedidos} jours après la demande. Si elle est approuvée, le nom reste aussi {registo} jours dans le journal des actions du responsable du site ; et, une fois la clé retirée, le nom et la quantité de numéros générés chaque jour restent avec elle, sans durée limite.",
        "expirados": "Ce qui dépasse sa durée cesse de fonctionner et est supprimé de la base de données la prochaine fois que quelqu'un en crée un autre du même type.",
        "estatisticas": "Statistiques : chaque enregistrement dure {eventos} jours et les mesures techniques du serveur {tecnicas} jours. De chaque jour, il reste un résumé avec les totaux seulement, sans durée limite.",
        "copias": "Sauvegardes : une fois par semaine, nous copions les commentaires, les codes, les dessins et tarifs partagés, les demandes et les noms des clés d'API, le journal des actions et les résumés quotidiens. Ce qui est supprimé ou dépasse sa durée quitte la base de données, mais peut rester dans l'une de ces copies jusqu'à {semanas} semaines, le temps qu'une autre copie hebdomadaire la remplace. Le responsable du site peut aussi faire une copie à la main, qui reste jusqu'à ce qu'il en fasse une autre.",
        "drand_titulo": "Tirage avec drand",
        "drand": "Sur la page du tirage, le bouton « {botao} » connecte votre navigateur directement à api.drand.sh, un service externe, qui reçoit donc votre adresse IP. Cela n'arrive que lorsque vous cliquez sur le bouton, et nous ne lui envoyons rien de votre tirage. Vous pouvez aussi saisir le code à la main.",
    },
    "de": {
        "titulo": "Speicherfristen und Sicherungskopien",
        "comentarios": "Kommentare: ohne Frist; sie bleiben gespeichert, bis der Betreiber sie löscht.",
        "guardados": "Codes von „{meus}“ (die Optionen und der Name, den Sie vergeben haben): {guardados} Tage nach Erstellung des Codes.",
        "partilhas": "Per Link geteilte Entwürfe und Preislisten: {partilhas} Tage, nachdem der Link zuletzt geöffnet wurde.",
        "pedidos": "Anfragen für einen API-Schlüssel (der Name, den Sie geschrieben haben): {pedidos} Tage nach der Anfrage. Wird sie genehmigt, bleibt der Name außerdem {registo} Tage im Aktionsprotokoll des Betreibers; und sobald Sie den Schlüssel abholen, bleiben der Name und die Menge der pro Tag erzeugten Nummern ohne Frist beim Schlüssel.",
        "expirados": "Was seine Frist überschreitet, funktioniert nicht mehr und wird aus der Datenbank gelöscht, sobald das nächste Mal jemand einen Eintrag derselben Art erstellt.",
        "estatisticas": "Statistik: Jeder Eintrag bleibt {eventos} Tage, die technischen Messwerte des Servers {tecnicas} Tage. Von jedem Tag bleibt eine Zusammenfassung nur mit Summen, ohne Frist.",
        "copias": "Sicherungskopien: Einmal pro Woche kopieren wir die Kommentare, die Codes, die geteilten Entwürfe und Preislisten, die Anfragen und die Namen der API-Schlüssel, das Aktionsprotokoll und die Tageszusammenfassungen. Was gelöscht wird oder seine Frist überschreitet, verschwindet aus der Datenbank, kann aber bis zu {semanas} Wochen in einer dieser Kopien bleiben, bis eine andere wöchentliche Kopie sie ersetzt. Der Betreiber kann auch von Hand eine Kopie anlegen; sie bleibt, bis er eine neue anlegt.",
        "drand_titulo": "Ziehung mit drand",
        "drand": "Auf der Ziehungsseite verbindet die Schaltfläche „{botao}“ Ihren Browser direkt mit api.drand.sh, einem externen Dienst, der dadurch Ihre IP-Adresse erhält. Das geschieht nur, wenn Sie auf die Schaltfläche klicken, und wir senden ihm nichts über Ihre Ziehung. Alternativ können Sie den Code von Hand eingeben.",
    },
    "it": {
        "titulo": "Tempi di conservazione e copie di sicurezza",
        "comentarios": "Commenti: senza scadenza; restano conservati finché il responsabile del sito non li elimina.",
        "guardados": "Codici di «{meus}» (le opzioni e il nome dato al salvataggio): {guardados} giorni dopo la creazione del codice.",
        "partilhas": "Disegni e listini condivisi con un link: {partilhas} giorni dopo l'ultima volta che qualcuno ha aperto il link.",
        "pedidos": "Richieste di chiave dell'API (il nome che ha scritto): {pedidos} giorni dopo la richiesta. Se viene approvata, il nome resta anche {registo} giorni nel registro delle azioni del responsabile del sito; e, quando ritira la chiave, il nome e la quantità di numeri generati ogni giorno restano con essa, senza scadenza.",
        "expirados": "Ciò che supera la scadenza smette di funzionare e viene eliminato dalla base di dati la volta successiva in cui qualcuno ne crea un altro dello stesso tipo.",
        "estatisticas": "Statistiche: ogni registrazione dura {eventos} giorni e le misurazioni tecniche del server {tecnicas} giorni. Di ogni giorno resta un riepilogo con i soli totali, senza scadenza.",
        "copias": "Copie di sicurezza: una volta alla settimana copiamo i commenti, i codici, i disegni e i listini condivisi, le richieste e i nomi delle chiavi dell'API, il registro delle azioni e i riepiloghi giornalieri. Ciò che viene eliminato o supera la scadenza esce dalla base di dati, ma può restare in una di queste copie fino a {semanas} settimane, finché un'altra copia settimanale non la sostituisce. Il responsabile del sito può anche fare una copia a mano, che resta finché non ne fa un'altra.",
        "drand_titulo": "Estrazione con drand",
        "drand": "Nella pagina dell'estrazione, il pulsante «{botao}» collega il suo browser direttamente ad api.drand.sh, un servizio esterno, che quindi riceve il suo indirizzo IP. Accade solo quando preme il pulsante e non gli inviamo nulla della sua estrazione. In alternativa può scrivere il codice a mano.",
    },
    "nl": {
        "titulo": "Bewaartermijnen en reservekopieën",
        "comentarios": "Reacties: geen termijn; ze blijven bewaard tot de beheerder ze verwijdert.",
        "guardados": "Codes van ‘{meus}’ (de opties en de naam die u eraan gaf): {guardados} dagen na het aanmaken van de code.",
        "partilhas": "Via een link gedeelde ontwerpen en prijslijsten: {partilhas} dagen nadat iemand de link voor het laatst opende.",
        "pedidos": "Aanvragen voor een API-sleutel (de naam die u schreef): {pedidos} dagen na de aanvraag. Wordt die goedgekeurd, dan blijft de naam ook {registo} dagen in het actielogboek van de beheerder; en zodra u de sleutel ophaalt, blijven de naam en de hoeveelheid nummers die per dag is gemaakt bij de sleutel, zonder termijn.",
        "expirados": "Wat de termijn overschrijdt, werkt niet meer en wordt uit de database verwijderd de volgende keer dat iemand iets van dezelfde soort aanmaakt.",
        "estatisticas": "Statistieken: elke registratie blijft {eventos} dagen en de technische metingen van de server {tecnicas} dagen. Van elke dag blijft een samenvatting met alleen totalen, zonder termijn.",
        "copias": "Reservekopieën: één keer per week kopiëren we de reacties, de codes, de gedeelde ontwerpen en prijslijsten, de aanvragen en de namen van de API-sleutels, het actielogboek en de dagelijkse samenvattingen. Wat wordt verwijderd of de termijn overschrijdt, verdwijnt uit de database, maar kan tot {semanas} weken in een van die kopieën blijven, tot een andere wekelijkse kopie haar vervangt. De beheerder kan ook met de hand een kopie maken; die blijft tot hij een nieuwe maakt.",
        "drand_titulo": "Trekking met drand",
        "drand": "Op de trekkingspagina verbindt de knop ‘{botao}’ uw browser rechtstreeks met api.drand.sh, een externe dienst, die daardoor uw IP-adres ontvangt. Dat gebeurt alleen als u op de knop drukt, en we sturen niets over uw trekking mee. U kunt de code ook met de hand typen.",
    },
    "pl": {
        "titulo": "Okresy przechowywania i kopie zapasowe",
        "comentarios": "Komentarze: bez terminu; są przechowywane, dopóki administrator serwisu ich nie usunie.",
        "guardados": "Kody z „{meus}” (opcje i nadana nazwa): {guardados} dni od utworzenia kodu.",
        "partilhas": "Projekty i cenniki udostępnione linkiem: {partilhas} dni od ostatniego otwarcia linku.",
        "pedidos": "Prośby o klucz API (wpisana nazwa): {pedidos} dni od prośby. Jeśli zostanie zatwierdzona, nazwa pozostaje też {registo} dni w rejestrze działań administratora serwisu; a po odebraniu klucza nazwa i liczba numerów generowanych każdego dnia pozostają przy nim bez terminu.",
        "expirados": "To, co przekroczy termin, przestaje działać i jest usuwane z bazy danych, gdy następnym razem ktoś utworzy pozycję tego samego rodzaju.",
        "estatisticas": "Statystyki: każdy zapis trwa {eventos} dni, a pomiary techniczne serwera {tecnicas} dni. Z każdego dnia pozostaje podsumowanie z samymi sumami, bez terminu.",
        "copias": "Kopie zapasowe: raz w tygodniu kopiujemy komentarze, kody, udostępnione projekty i cenniki, prośby i nazwy kluczy API, rejestr działań oraz dzienne podsumowania. To, co zostanie usunięte lub przekroczy termin, znika z bazy danych, ale może pozostać w jednej z tych kopii do {semanas} tygodni, aż zastąpi ją inna kopia tygodniowa. Administrator serwisu może też zrobić kopię ręcznie; pozostaje ona, dopóki nie zrobi następnej.",
        "drand_titulo": "Losowanie z drand",
        "drand": "Na stronie losowania przycisk „{botao}” łączy przeglądarkę bezpośrednio z api.drand.sh, usługą zewnętrzną, która przez to otrzymuje adres IP. Dzieje się to tylko po naciśnięciu przycisku i nie wysyłamy jej niczego o losowaniu. Kod można też wpisać ręcznie.",
    },
    "sv": {
        "titulo": "Lagringstider och säkerhetskopior",
        "comentarios": "Kommentarer: ingen tidsgräns; de sparas tills webbplatsens ansvarige raderar dem.",
        "guardados": "Koder från ”{meus}” (alternativen och namnet du gav): {guardados} dagar efter att koden skapades.",
        "partilhas": "Designer och prislistor som delats med länk: {partilhas} dagar efter att någon senast öppnade länken.",
        "pedidos": "Förfrågningar om API-nyckel (namnet du skrev): {pedidos} dagar efter förfrågan. Om den godkänns ligger namnet också kvar {registo} dagar i den ansvariges åtgärdslogg; och när du hämtar nyckeln följer namnet och mängden nummer som skapas varje dag med den, utan tidsgräns.",
        "expirados": "Det som passerar sin tidsgräns slutar fungera och raderas från databasen nästa gång någon skapar något av samma slag.",
        "estatisticas": "Statistik: varje post finns kvar i {eventos} dagar och serverns tekniska mätvärden i {tecnicas} dagar. Från varje dag sparas en sammanfattning med enbart summor, utan tidsgräns.",
        "copias": "Säkerhetskopior: en gång i veckan kopierar vi kommentarerna, koderna, de delade designerna och prislistorna, förfrågningarna och namnen på API-nycklarna, åtgärdsloggen och de dagliga sammanfattningarna. Det som raderas eller passerar sin tidsgräns försvinner ur databasen men kan finnas kvar i en av kopiorna i upp till {semanas} veckor, tills en annan veckokopia ersätter den. Webbplatsens ansvarige kan också göra en kopia för hand, som finns kvar tills en ny görs.",
        "drand_titulo": "Dragning med drand",
        "drand": "På dragningssidan ansluter knappen ”{botao}” din webbläsare direkt till api.drand.sh, en extern tjänst, som därmed får din IP-adress. Det händer bara när du trycker på knappen, och vi skickar inget om din dragning dit. Du kan också skriva in koden för hand.",
    },
    "cs": {
        "titulo": "Doby uchování a zálohy",
        "comentarios": "Komentáře: bez lhůty; uchovávají se, dokud je provozovatel webu nesmaže.",
        "guardados": "Kódy z „{meus}“ (volby a název, který jste dali): {guardados} dní od vytvoření kódu.",
        "partilhas": "Návrhy a ceníky sdílené odkazem: {partilhas} dní od posledního otevření odkazu.",
        "pedidos": "Žádosti o klíč API (jméno, které jste napsali): {pedidos} dní od žádosti. Je-li schválena, zůstává jméno také {registo} dní v záznamu akcí provozovatele webu; a po vyzvednutí klíče zůstávají jméno a množství čísel vytvořených každý den u klíče bez lhůty.",
        "expirados": "Co překročí lhůtu, přestane fungovat a smaže se z databáze, až příště někdo vytvoří další položku stejného druhu.",
        "estatisticas": "Statistiky: každý záznam trvá {eventos} dní a technická měření serveru {tecnicas} dní. Z každého dne zůstává souhrn jen s celkovými počty, bez lhůty.",
        "copias": "Zálohy: jednou týdně kopírujeme komentáře, kódy, sdílené návrhy a ceníky, žádosti a názvy klíčů API, záznam akcí a denní souhrny. Co se smaže nebo překročí lhůtu, zmizí z databáze, ale může zůstat v některé z těchto kopií až {semanas} týdnů, dokud ji nenahradí jiná týdenní kopie. Provozovatel webu může také udělat kopii ručně; ta zůstává, dokud neudělá další.",
        "drand_titulo": "Losování s drand",
        "drand": "Na stránce losování připojí tlačítko „{botao}“ váš prohlížeč přímo k api.drand.sh, externí službě, která tak dostane vaši IP adresu. Stane se to jen po stisknutí tlačítka a o vašem losování jí nic neposíláme. Kód můžete také napsat ručně.",
    },
    "ro": {
        "titulo": "Termene de păstrare și copii de siguranță",
        "comentarios": "Comentarii: fără termen; sunt păstrate până când responsabilul site-ului le șterge.",
        "guardados": "Codurile din „{meus}” (opțiunile și numele dat salvării): {guardados} de zile de la crearea codului.",
        "partilhas": "Desene și liste de prețuri partajate prin link: {partilhas} de zile de la ultima deschidere a linkului.",
        "pedidos": "Cereri de cheie API (numele scris): {pedidos} de zile de la cerere. Dacă este aprobată, numele rămâne și {registo} de zile în registrul de acțiuni al responsabilului site-ului; iar după ridicarea cheii, numele și cantitatea de numere generate în fiecare zi rămân cu ea, fără termen.",
        "expirados": "Ce depășește termenul nu mai funcționează și se șterge din baza de date data viitoare când cineva creează altul de același tip.",
        "estatisticas": "Statistici: fiecare înregistrare durează {eventos} de zile, iar măsurătorile tehnice ale serverului {tecnicas} de zile. Din fiecare zi rămâne un rezumat doar cu totaluri, fără termen.",
        "copias": "Copii de siguranță: o dată pe săptămână copiem comentariile, codurile, desenele și listele de prețuri partajate, cererile și numele cheilor API, registrul de acțiuni și rezumatele zilnice. Ce este șters sau depășește termenul iese din baza de date, dar poate rămâne într-una dintre aceste copii până la {semanas} săptămâni, până când o altă copie săptămânală o înlocuiește. Responsabilul site-ului poate face și o copie manuală, care rămâne până face alta.",
        "drand_titulo": "Extragere cu drand",
        "drand": "Pe pagina extragerii, butonul „{botao}” conectează browserul direct la api.drand.sh, un serviciu extern, care primește astfel adresa IP. Se întâmplă doar când apăsați butonul și nu îi trimitem nimic despre extragere. Ca alternativă, puteți scrie codul de mână.",
    },
    "el": {
        "titulo": "Χρόνοι διατήρησης και αντίγραφα ασφαλείας",
        "comentarios": "Σχόλια: χωρίς προθεσμία· φυλάσσονται ώσπου να τα διαγράψει ο υπεύθυνος του ιστότοπου.",
        "guardados": "Κωδικοί από «{meus}» (οι επιλογές και το όνομα που δώσατε): {guardados} ημέρες από τη δημιουργία του κωδικού.",
        "partilhas": "Σχέδια και τιμοκατάλογοι που μοιράστηκαν με σύνδεσμο: {partilhas} ημέρες από την τελευταία φορά που κάποιος άνοιξε τον σύνδεσμο.",
        "pedidos": "Αιτήματα κλειδιού API (το όνομα που γράψατε): {pedidos} ημέρες από το αίτημα. Αν εγκριθεί, το όνομα μένει επίσης {registo} ημέρες στο αρχείο ενεργειών του υπευθύνου του ιστότοπου· και, όταν παραλάβετε το κλειδί, το όνομα και η ποσότητα των αριθμών που δημιουργούνται κάθε ημέρα μένουν μαζί του, χωρίς προθεσμία.",
        "expirados": "Ό,τι ξεπερνά την προθεσμία παύει να λειτουργεί και διαγράφεται από τη βάση δεδομένων την επόμενη φορά που κάποιος θα δημιουργήσει άλλο του ίδιου είδους.",
        "estatisticas": "Στατιστικά: κάθε εγγραφή διαρκεί {eventos} ημέρες και οι τεχνικές μετρήσεις του διακομιστή {tecnicas} ημέρες. Από κάθε ημέρα μένει μια σύνοψη μόνο με σύνολα, χωρίς προθεσμία.",
        "copias": "Αντίγραφα ασφαλείας: μία φορά την εβδομάδα αντιγράφουμε τα σχόλια, τους κωδικούς, τα κοινόχρηστα σχέδια και τους τιμοκαταλόγους, τα αιτήματα και τα ονόματα των κλειδιών API, το αρχείο ενεργειών και τις ημερήσιες συνόψεις. Ό,τι διαγράφεται ή ξεπερνά την προθεσμία φεύγει από τη βάση δεδομένων, αλλά μπορεί να παραμείνει σε ένα από αυτά τα αντίγραφα έως {semanas} εβδομάδες, ώσπου να το αντικαταστήσει άλλο εβδομαδιαίο αντίγραφο. Ο υπεύθυνος του ιστότοπου μπορεί επίσης να κάνει αντίγραφο με το χέρι, που μένει ώσπου να κάνει άλλο.",
        "drand_titulo": "Κλήρωση με το drand",
        "drand": "Στη σελίδα της κλήρωσης, το κουμπί «{botao}» συνδέει τον περιηγητή σας απευθείας με το api.drand.sh, μια εξωτερική υπηρεσία, που έτσι λαμβάνει τη διεύθυνση IP σας. Συμβαίνει μόνο όταν πατάτε το κουμπί και δεν της στέλνουμε τίποτα για την κλήρωσή σας. Εναλλακτικά, μπορείτε να γράψετε τον κωδικό με το χέρι.",
    },
    "ru": {
        "titulo": "Сроки хранения и резервные копии",
        "comentarios": "Отзывы: без срока; хранятся, пока владелец сайта их не удалит.",
        "guardados": "Коды из «{meus}» (параметры и данное вами название): {guardados} дней после создания кода.",
        "partilhas": "Макеты и прайс-листы, которыми поделились по ссылке: {partilhas} дней после того, как ссылку открывали в последний раз.",
        "pedidos": "Запросы ключа API (имя, которое вы написали): {pedidos} дней после запроса. Если запрос одобрен, имя также остаётся {registo} дней в журнале действий владельца сайта; а когда вы получите ключ, имя и количество номеров, созданных за каждый день, остаются при нём без срока.",
        "expirados": "То, что превысило срок, перестаёт работать и удаляется из базы данных, когда кто-нибудь в следующий раз создаст запись того же вида.",
        "estatisticas": "Статистика: каждая запись хранится {eventos} дней, а технические измерения сервера — {tecnicas} дней. За каждый день остаётся сводка только с итогами, без срока.",
        "copias": "Резервные копии: раз в неделю мы копируем отзывы, коды, макеты и прайс-листы, которыми поделились, запросы и имена ключей API, журнал действий и ежедневные сводки. То, что удалено или превысило срок, исчезает из базы данных, но может оставаться в одной из этих копий до {semanas} недель, пока её не заменит другая еженедельная копия. Владелец сайта может также сделать копию вручную; она хранится, пока он не сделает новую.",
        "drand_titulo": "Розыгрыш с drand",
        "drand": "На странице розыгрыша кнопка «{botao}» подключает ваш браузер напрямую к api.drand.sh, внешнему сервису, который поэтому получает ваш IP-адрес. Это происходит только при нажатии кнопки, и мы ничего не отправляем ему о вашем розыгрыше. Код можно также ввести вручную.",
    },
    "tr": {
        "titulo": "Saklama süreleri ve yedekler",
        "comentarios": "Yorumlar: süre sınırı yoktur; site sorumlusu silene kadar saklanır.",
        "guardados": "«{meus}» kodları (seçenekler ve kayda verdiğiniz ad): kod oluşturulduktan sonra {guardados} gün.",
        "partilhas": "Bağlantıyla paylaşılan tasarımlar ve fiyat listeleri: bağlantı son açıldıktan sonra {partilhas} gün.",
        "pedidos": "API anahtarı istekleri (yazdığınız ad): istekten sonra {pedidos} gün. İstek onaylanırsa ad, site sorumlusunun işlem kaydında da {registo} gün kalır; anahtarı aldığınızda ad ve her gün üretilen numara miktarı süre sınırı olmadan anahtarla birlikte kalır.",
        "expirados": "Süresi geçen şey çalışmaz olur ve biri aynı türden bir yenisini oluşturduğunda veritabanından silinir.",
        "estatisticas": "İstatistikler: her kayıt {eventos} gün, sunucunun teknik ölçümleri {tecnicas} gün kalır. Her günden yalnızca toplamları içeren bir özet süre sınırı olmadan kalır.",
        "copias": "Yedekler: haftada bir kez yorumları, kodları, paylaşılan tasarımları ve fiyat listelerini, API anahtarı isteklerini ve anahtar adlarını, işlem kaydını ve günlük özetleri kopyalarız. Silinen veya süresi geçen şey veritabanından çıkar ama başka bir haftalık yedek yerini alana kadar bu yedeklerden birinde en fazla {semanas} hafta kalabilir. Site sorumlusu elle de yedek alabilir; o yedek, yenisi alınana kadar kalır.",
        "drand_titulo": "drand ile çekiliş",
        "drand": "Çekiliş sayfasında “{botao}” düğmesi tarayıcınızı doğrudan harici bir hizmet olan api.drand.sh adresine bağlar; bu hizmet böylece IP adresinizi alır. Bu yalnızca düğmeye bastığınızda olur ve çekilişinizle ilgili hiçbir şey göndermeyiz. Kodu elle de yazabilirsiniz.",
    },
    "zh": {
        "titulo": "保存期限与备份",
        "comentarios": "评论：没有期限；保存到网站负责人删除为止。",
        "guardados": "“{meus}”的代码（选项和您起的名称）：创建代码后 {guardados} 天。",
        "partilhas": "通过链接分享的设计和价目表：最后一次有人打开链接后 {partilhas} 天。",
        "pedidos": "API 密钥申请（您填写的名称）：申请后 {pedidos} 天。如获批准，该名称还会在网站负责人的操作记录中保留 {registo} 天；您领取密钥后，名称和每天生成的号码数量会随密钥保留，没有期限。",
        "expirados": "超过期限的内容会停止使用，并在下次有人创建同类内容时从数据库中删除。",
        "estatisticas": "统计：每条记录保留 {eventos} 天，服务器的技术测量数据保留 {tecnicas} 天。每天留下一份仅含总数的摘要，没有期限。",
        "copias": "备份：我们每周复制一次评论、代码、分享的设计和价目表、API 密钥的申请和名称、操作记录以及每日摘要。被删除或超过期限的内容会从数据库中移除，但可能在其中一份备份中最多再保留 {semanas} 周，直到被另一份每周备份替换。网站负责人也可以手动备份，该备份会保留到下一次手动备份为止。",
        "drand_titulo": "使用 drand 抽奖",
        "drand": "在抽奖页面，“{botao}”按钮会让您的浏览器直接连接到外部服务 api.drand.sh，因此该服务会收到您的 IP 地址。只有在您按下按钮时才会发生，我们不会向其发送您抽奖的任何内容。您也可以手动输入代码。",
    },
    "ja": {
        "titulo": "保存期間とバックアップ",
        "comentarios": "コメント：期限はなく、サイト運営者が削除するまで保存されます。",
        "guardados": "「{meus}」のコード（設定と付けた名前）：コードの作成から{guardados}日間。",
        "partilhas": "リンクで共有されたデザインと価格表：最後にリンクが開かれてから{partilhas}日間。",
        "pedidos": "APIキーの申請（入力した名前）：申請から{pedidos}日間。承認された場合、名前はサイト運営者の操作記録にも{registo}日間残ります。キーを受け取ると、名前と1日ごとに生成された番号の数がキーとともに期限なく残ります。",
        "expirados": "期限を過ぎたものは使えなくなり、次に誰かが同じ種類のものを作成したときにデータベースから削除されます。",
        "estatisticas": "統計：各記録は{eventos}日間、サーバーの技術的な測定値は{tecnicas}日間保存されます。1日ごとに合計だけの要約が期限なく残ります。",
        "copias": "バックアップ：週に1回、コメント、コード、共有されたデザインと価格表、APIキーの申請と名前、操作記録、日ごとの要約をコピーします。削除されたものや期限を過ぎたものはデータベースから消えますが、別の週のコピーに置き換えられるまで、最長{semanas}週間いずれかのコピーに残ることがあります。サイト運営者は手動でもコピーを作成でき、次に手動で作成するまで残ります。",
        "drand_titulo": "drand を使う抽選",
        "drand": "抽選ページの「{botao}」ボタンは、ブラウザを外部サービスの api.drand.sh に直接接続するため、そのサービスにIPアドレスが伝わります。ボタンを押したときだけ起こり、抽選の内容は何も送信しません。コードを手で入力することもできます。",
    },
    "ko": {
        "titulo": "보관 기간과 백업",
        "comentarios": "댓글: 기한이 없으며 사이트 운영자가 삭제할 때까지 보관됩니다.",
        "guardados": "'{meus}' 코드(옵션과 직접 붙인 이름): 코드를 만든 날부터 {guardados}일.",
        "partilhas": "링크로 공유한 디자인과 가격표: 마지막으로 링크가 열린 날부터 {partilhas}일.",
        "pedidos": "API 키 신청(작성하신 이름): 신청일부터 {pedidos}일. 승인되면 이름은 사이트 운영자의 작업 기록에도 {registo}일 동안 남습니다. 키를 받으면 이름과 하루에 생성한 번호 수량이 기한 없이 키와 함께 남습니다.",
        "expirados": "기한이 지난 것은 작동하지 않으며, 다음에 누군가 같은 종류를 만들 때 데이터베이스에서 삭제됩니다.",
        "estatisticas": "통계: 각 기록은 {eventos}일, 서버의 기술 측정값은 {tecnicas}일 동안 보관됩니다. 날마다 합계만 담긴 요약이 기한 없이 남습니다.",
        "copias": "백업: 일주일에 한 번 댓글, 코드, 공유된 디자인과 가격표, API 키 신청과 이름, 작업 기록, 일별 요약을 복사합니다. 삭제되거나 기한이 지난 것은 데이터베이스에서 사라지지만, 다른 주간 백업이 대체할 때까지 최대 {semanas}주 동안 그 백업 중 하나에 남을 수 있습니다. 사이트 운영자는 직접 백업을 만들 수도 있으며, 이 백업은 다시 만들 때까지 남습니다.",
        "drand_titulo": "drand를 이용한 추첨",
        "drand": "추첨 페이지의 “{botao}” 버튼은 브라우저를 외부 서비스인 api.drand.sh에 직접 연결하므로 그 서비스가 IP 주소를 받습니다. 버튼을 누를 때만 일어나며, 추첨에 관한 것은 아무것도 보내지 않습니다. 코드를 직접 입력할 수도 있습니다.",
    },
    "hi": {
        "titulo": "रखने की अवधि और बैकअप",
        "comentarios": "टिप्पणियाँ: कोई अवधि नहीं; जब तक साइट का ज़िम्मेदार व्यक्ति उन्हें न मिटाए, वे रहती हैं।",
        "guardados": "“{meus}” के कोड (विकल्प और आपका दिया नाम): कोड बनने के {guardados} दिन बाद तक।",
        "partilhas": "लिंक से साझा किए गए डिज़ाइन और मूल्य-सूचियाँ: लिंक आखिरी बार खुलने के {partilhas} दिन बाद तक।",
        "pedidos": "API कुंजी के अनुरोध (आपका लिखा नाम): अनुरोध के {pedidos} दिन बाद तक। स्वीकृत होने पर नाम साइट के ज़िम्मेदार व्यक्ति के कार्य-लॉग में भी {registo} दिन रहता है; और कुंजी लेने पर नाम और हर दिन बनाए गए नंबरों की मात्रा बिना अवधि के उसके साथ रहती है।",
        "expirados": "जिसकी अवधि बीत जाती है वह काम करना बंद कर देता है और अगली बार जब कोई उसी तरह का नया बनाता है, तब डेटाबेस से मिटा दिया जाता है।",
        "estatisticas": "आँकड़े: हर रिकॉर्ड {eventos} दिन और सर्वर के तकनीकी माप {tecnicas} दिन रहते हैं। हर दिन का केवल योगों वाला सारांश बिना अवधि के रहता है।",
        "copias": "बैकअप: सप्ताह में एक बार हम टिप्पणियाँ, कोड, साझा डिज़ाइन और मूल्य-सूचियाँ, API कुंजी के अनुरोध और नाम, कार्य-लॉग और दैनिक सारांश कॉपी करते हैं। जो मिटाया जाए या जिसकी अवधि बीत जाए वह डेटाबेस से हट जाता है, पर इनमें से किसी कॉपी में {semanas} सप्ताह तक रह सकता है, जब तक कोई दूसरी साप्ताहिक कॉपी उसकी जगह न ले। साइट का ज़िम्मेदार व्यक्ति हाथ से भी कॉपी बना सकता है, जो अगली बनाने तक रहती है।",
        "drand_titulo": "drand के साथ ड्रॉ",
        "drand": "ड्रॉ के पेज पर “{botao}” बटन आपके ब्राउज़र को सीधे एक बाहरी सेवा api.drand.sh से जोड़ता है, इसलिए उसे आपका IP पता मिलता है। यह केवल बटन दबाने पर होता है और हम उसे आपके ड्रॉ के बारे में कुछ नहीं भेजते। आप कोड हाथ से भी लिख सकते हैं।",
    },
    "ca": {
        "titulo": "Terminis i còpies de seguretat",
        "comentarios": "Comentaris: no tenen termini; es desen fins que el responsable del lloc els esborra.",
        "guardados": "Codis d'«{meus}» (les opcions i el nom que vau donar al desat): {guardados} dies després de crear el codi.",
        "partilhas": "Dissenys i llistes de preus compartits per enllaç: {partilhas} dies després de l'última vegada que algú va obrir l'enllaç.",
        "pedidos": "Sol·licituds de clau de l'API (el nom que vau escriure): {pedidos} dies després de la sol·licitud. Si s'aprova, el nom queda també {registo} dies al registre d'accions del responsable del lloc; i, quan recolliu la clau, el nom i la quantitat de números generats cada dia queden amb ella, sense termini.",
        "expirados": "El que supera el termini deixa de funcionar i s'esborra de la base de dades la propera vegada que algú en creï un altre del mateix tipus.",
        "estatisticas": "Estadístiques: cada registre dura {eventos} dies i els mesuraments tècnics del servidor {tecnicas} dies. De cada dia queda un resum només amb totals, sense termini.",
        "copias": "Còpies de seguretat: un cop per setmana copiem els comentaris, els codis, els dissenys i llistes de preus compartits, les sol·licituds i els noms de les claus de l'API, el registre d'accions i els resums diaris. El que s'esborra o supera el termini surt de la base de dades, però pot continuar en una d'aquestes còpies fins a {semanas} setmanes, fins que una altra còpia setmanal la substitueixi. El responsable del lloc també pot fer una còpia a mà, que es queda fins que en fa una altra.",
        "drand_titulo": "Sorteig amb drand",
        "drand": "A la pàgina del sorteig, el botó «{botao}» connecta el vostre navegador directament amb api.drand.sh, un servei extern, que per això rep la vostra adreça IP. Només passa quan premeu el botó, i no li enviem res del vostre sorteig. Com a alternativa, podeu escriure el codi a mà.",
    },
    "uk": {
        "titulo": "Строки зберігання та резервні копії",
        "comentarios": "Відгуки: без строку; зберігаються, доки власник сайту їх не видалить.",
        "guardados": "Коди з «{meus}» (параметри та дана вами назва): {guardados} днів після створення коду.",
        "partilhas": "Макети та прайс-листи, якими поділилися за посиланням: {partilhas} днів після того, як посилання відкривали востаннє.",
        "pedidos": "Запити ключа API (ім'я, яке ви написали): {pedidos} днів після запиту. Якщо запит схвалено, ім'я також залишається {registo} днів у журналі дій власника сайту; а коли ви отримаєте ключ, ім'я та кількість номерів, створених за кожен день, залишаються при ньому без строку.",
        "expirados": "Те, що перевищило строк, перестає працювати й видаляється з бази даних, коли хтось наступного разу створить запис того самого виду.",
        "estatisticas": "Статистика: кожен запис зберігається {eventos} днів, а технічні вимірювання сервера — {tecnicas} днів. За кожен день залишається зведення лише з підсумками, без строку.",
        "copias": "Резервні копії: раз на тиждень ми копіюємо відгуки, коди, макети та прайс-листи, якими поділилися, запити та імена ключів API, журнал дій і щоденні зведення. Те, що видалено або перевищило строк, зникає з бази даних, але може залишатися в одній із цих копій до {semanas} тижнів, доки її не замінить інша щотижнева копія. Власник сайту може також зробити копію вручну; вона зберігається, доки він не зробить нову.",
        "drand_titulo": "Розіграш із drand",
        "drand": "На сторінці розіграшу кнопка «{botao}» під'єднує ваш браузер безпосередньо до api.drand.sh, зовнішнього сервісу, який через це отримує вашу IP-адресу. Це відбувається лише після натискання кнопки, і ми нічого не надсилаємо йому про ваш розіграш. Код можна також ввести вручну.",
    },
    "id": {
        "titulo": "Masa simpan dan cadangan",
        "comentarios": "Komentar: tanpa batas waktu; disimpan sampai pengelola situs menghapusnya.",
        "guardados": "Kode dari «{meus}» (opsi dan nama yang Anda berikan): {guardados} hari setelah kode dibuat.",
        "partilhas": "Desain dan daftar harga yang dibagikan lewat tautan: {partilhas} hari setelah tautan terakhir kali dibuka.",
        "pedidos": "Permintaan kunci API (nama yang Anda tulis): {pedidos} hari setelah permintaan. Jika disetujui, nama itu juga tersimpan {registo} hari di catatan tindakan pengelola situs; dan setelah kunci Anda ambil, nama serta jumlah nomor yang dibuat tiap hari tetap bersama kunci itu, tanpa batas waktu.",
        "expirados": "Yang melewati batas waktu berhenti berfungsi dan dihapus dari basis data saat berikutnya seseorang membuat yang sejenis.",
        "estatisticas": "Statistik: tiap catatan bertahan {eventos} hari dan pengukuran teknis server {tecnicas} hari. Dari tiap hari tersisa ringkasan yang hanya berisi jumlah total, tanpa batas waktu.",
        "copias": "Cadangan: sekali seminggu kami menyalin komentar, kode, desain dan daftar harga yang dibagikan, permintaan dan nama kunci API, catatan tindakan, serta ringkasan harian. Yang dihapus atau melewati batas waktu keluar dari basis data, tetapi dapat tetap ada di salah satu cadangan itu hingga {semanas} minggu, sampai cadangan mingguan lain menggantikannya. Pengelola situs juga dapat membuat cadangan secara manual, yang tetap ada sampai ia membuat yang baru.",
        "drand_titulo": "Undian dengan drand",
        "drand": "Di halaman undian, tombol «{botao}» menghubungkan browser Anda langsung ke api.drand.sh, layanan eksternal, yang karena itu menerima alamat IP Anda. Ini hanya terjadi saat Anda menekan tombol, dan kami tidak mengirim apa pun tentang undian Anda. Sebagai alternatif, Anda dapat menulis kodenya sendiri.",
    },
    "vi": {
        "titulo": "Thời hạn lưu giữ và bản sao lưu",
        "comentarios": "Bình luận: không có thời hạn; được lưu cho đến khi người phụ trách trang xóa.",
        "guardados": "Mã của «{meus}» (các tùy chọn và tên bạn đặt): {guardados} ngày sau khi tạo mã.",
        "partilhas": "Thiết kế và bảng giá chia sẻ bằng liên kết: {partilhas} ngày sau lần cuối có người mở liên kết.",
        "pedidos": "Yêu cầu khóa API (tên bạn đã viết): {pedidos} ngày sau khi yêu cầu. Nếu được duyệt, tên đó còn nằm {registo} ngày trong nhật ký thao tác của người phụ trách trang; và khi bạn nhận khóa, tên cùng số lượng số được tạo mỗi ngày sẽ đi kèm khóa, không có thời hạn.",
        "expirados": "Những gì quá thời hạn sẽ ngừng hoạt động và bị xóa khỏi cơ sở dữ liệu vào lần tiếp theo có người tạo một mục cùng loại.",
        "estatisticas": "Thống kê: mỗi bản ghi được giữ {eventos} ngày và các phép đo kỹ thuật của máy chủ {tecnicas} ngày. Mỗi ngày còn lại một bản tóm tắt chỉ có tổng số, không có thời hạn.",
        "copias": "Bản sao lưu: mỗi tuần một lần, chúng tôi sao chép bình luận, mã, thiết kế và bảng giá đã chia sẻ, yêu cầu và tên khóa API, nhật ký thao tác và các bản tóm tắt hằng ngày. Những gì bị xóa hoặc quá thời hạn sẽ rời khỏi cơ sở dữ liệu, nhưng có thể còn trong một bản sao lưu đó tới {semanas} tuần, cho đến khi một bản sao lưu hằng tuần khác thay thế. Người phụ trách trang cũng có thể sao lưu thủ công; bản đó được giữ cho đến khi họ tạo bản khác.",
        "drand_titulo": "Rút thăm với drand",
        "drand": "Trên trang rút thăm, nút «{botao}» kết nối trình duyệt của bạn trực tiếp với api.drand.sh, một dịch vụ bên ngoài, nên dịch vụ này nhận địa chỉ IP của bạn. Điều này chỉ xảy ra khi bạn nhấn nút, và chúng tôi không gửi cho họ gì về lượt rút thăm của bạn. Bạn cũng có thể tự nhập mã.",
    },
}


def paragrafos(lingua: str) -> dict[str, str]:
    """Os parágrafos da secção dos prazos que valem com a configuração atual, pela ordem em que aparecem, com os prazos do código."""
    d, valores = TEXTOS.get(lingua, TEXTOS["pt"]), _valores(lingua)
    fora = {"titulo", "drand_titulo", "drand"}
    if not config.database_url():
        fora.add("partilhas")
    if not copia.ativa():
        fora.add("copias")
    return {k: v.format_map(valores) for k, v in d.items() if k not in fora}


def aplicar(pagina: dict, lingua: str) -> dict:
    """A página de privacidade com as secções dos prazos e do drand (`pagina` já copiada e preenchida, ainda sem as outras secções acrescentadas)."""
    d = TEXTOS.get(lingua, TEXTOS["pt"])
    pagina["seccoes"][5:5] = [{"titulo": d["titulo"], "paragrafos": list(paragrafos(lingua).values())},
                              {"titulo": d["drand_titulo"], "paragrafos": [d["drand"].format_map(_valores(lingua))]}]
    return pagina


from core import ptbr  # noqa: E402

TEXTOS["pt-br"] = ptbr.derivar_tudo(TEXTOS["pt"])       # o português do Brasil deriva-se do de Portugal (core/ptbr.py)
