ARTIGOS = {
    "passos": {
        "titulo": "Créer des billets de tombola numérotés en 4 étapes",
        "resumo": "Guide complet du générateur : charger le modèle, choisir les numéros, créer le PDF, suivre les ventes et tirer le gagnant, sans créer de compte.",
        "seccoes": [
            {"titulo": "Avant de commencer", "paragrafos": [
                "Une tombola réunit trois tâches : faire les billets, savoir qui a pris chaque numéro et tirer le gagnant sans contestation. Cet article suit cet ordre, avec un exemple que vous pouvez reprendre : une association qui veut 1000 billets pour la fête d'été.",
                "Il vous faut un ordinateur ou un téléphone avec un navigateur. Aucun compte n'est nécessaire. Pour l'autorisation, renseignez-vous auprès de l'autorité locale, car les règles varient d'un pays à l'autre. Vérifiez-le avant de vendre le premier billet.",
                "Si vous utilisez votre propre dessin, préparez deux fichiers : le modèle du billet en PDF et un second fichier avec les chiffres de 0 à 9 dans la même police. Si vous n'avez aucun dessin, il y en a {desenhos} prêts à l'emploi sur le site.",
            ]},
            {"titulo": "Étape 1 : le modèle du billet", "paragrafos": [
                "Ouvrez la page {criar:pour créer les tombolas}. Dans Canva, ou dans un autre logiciel, écrivez le numéro d'exemple 0001 sur le talon et sur la partie principale du billet, puis exportez en PDF. Le numéro doit être du texte, pas une image. Seule la première page est utilisée.",
                "Vous pouvez fournir un billet seul ou une feuille déjà composée avec 0001, 0002, 0003 et ainsi de suite. Quand le modèle ne comporte qu'un billet, le générateur remplit la feuille avec le maximum de copies possible et affiche les champs {t:lay_papel}, {t:lay_margem} et {t:lay_por_folha}. Si plus de 24 billets tiennent, il vous prévient qu'ils seront petits et difficiles à découper.",
                "Sans dessin, vous avez deux options à cette étape : la galerie de {modelos:modèles prêts à l'emploi} ou l'{editor}. Dans les deux cas, les chiffres sont prêts et vous pouvez passer l'étape 2.",
            ]},
            {"titulo": "Étape 2 : la police des numéros", "paragrafos": [
                "Le générateur écrit les numéros dans la même police que votre dessin, il lui faut donc voir les dix chiffres. Le mieux est un PDF contenant le texte 0123456789, dans la même police et la même graisse, car le résultat reste net à toutes les tailles. Un PNG ou un JPG convient aussi, avec les chiffres alignés et un petit espace entre eux. Chaque fichier peut peser jusqu'à {upload_mb} Mo.",
                "Une fois les deux fichiers envoyés, le site indique combien de billets il trouve par page et quels numéros d'exemple il a lus. S'il ne trouve pas 0001, revenez à votre dessin et vérifiez que le numéro est bien du texte.",
            ]},
            {"titulo": "Étape 3 : les numéros", "paragrafos": [
                "Pour l'exemple de l'association, saisissez 1 dans {t:de} et 1000 dans {t:ate}. Le champ {t:algarismos} indique le nombre de chiffres : avec 4, le premier billet affiche 0001. Si vous voulez vendre des carnets distincts, saisissez un préfixe dans {t:web_prefixos} : A- donne A-0001. Avec A- et B-, chaque série reprend la plage et a ses propres PDF. Dans {t:web_saltar}, vous pouvez retirer des numéros, par exemple 13, 100-110.",
                "Si vous coupez les feuilles à la guillotine, activez {t:web_marcas}. Si vous saisissez le prix dans {t:web_preco_cada}, le site indique ce que rapporte la tombola si tout est vendu. Avec 1000 billets à 2 euros, cela fait 2000 euros avant les frais.",
                "Il y a deux façons de recevoir le résultat. {t:modo_varios} répartit le travail en fichiers contenant un nombre maximum de numéros, qui doit être un multiple des billets par feuille. {t:modo_unico} regroupe tout dans un seul fichier.",
            ]},
            {"titulo": "Étape 4 : générer et imprimer", "paragrafos": [
                "Renseignez le {t:nome_ficheiros}, qui est obligatoire. Cliquez sur {t:previa} pour voir la première feuille avec de vrais numéros et vérifier la police, la taille et la position. Puis cliquez sur {t:gerar}. Chaque PDF est contrôlé à la fin : pages et numéros.",
                "Un seul fichier se télécharge en PDF. Plusieurs fichiers se téléchargent dans un ZIP. Les noms reprennent ce que vous avez saisi suivi de la plage, par exemple « Fête d'été - 0001 - 0300.pdf ». À l'impression, choisissez « Taille réelle » ou 100 %, jamais « Ajuster à la page », sinon les billets changeront de taille.",
            ]},
            {"titulo": "Suivre les ventes", "paragrafos": [
                "Numéroter n'est que la moitié du travail. {t:web_exportar_csv} produit un fichier qui s'ouvre dans Excel ou Calc, avec une ligne par billet et des colonnes vides pour le nom, le contact et le paiement. {t:web_folha_controlo} fournit la même chose en PDF, à imprimer et à remplir à la main sur un stand sans ordinateur.",
                "Le bouton {t:web_copiar_ligacao} copie une adresse qui contient les numéros et les options choisis. Il ne contient ni votre modèle ni les chiffres : quiconque l'ouvre doit envoyer les fichiers. C'est pratique pour transmettre les réglages à un collègue ou pour ne pas les ressaisir.",
            ]},
            {"titulo": "Le tirage et les autres outils", "paragrafos": [
                "Une fois les ventes closes, utilisez la page du {sorteio:tirage au sort}. Saisissez le premier et le dernier numéro, retirez ceux qui n'ont pas été vendus et utilisez un code public que personne ne contrôle. Chacun peut refaire le calcul et vérifier le résultat.",
                "Autour de la tombola, d'autres outils existent : le {calculadora} pour fixer le prix, l'{cartaz:affiche} pour l'annoncer, le {precario} pour le stand de nourriture et le {calendario}. Le site est disponible en {n_linguas} langues. Si vous préférez apprendre en images, suivez le {tutorial:tutoriel pas à pas}.",
            ]},
            {"titulo": "Liste pour le jour de l'impression", "paragrafos": ["Avant d'envoyer le tout à l'imprimante, prenez cinq minutes pour vérifier :"], "lista": [
                "Autorisation ou déclaration confirmée, si elle est nécessaire.",
                "Date du tirage, lots et contact visibles sur le billet.",
                "Aperçu contrôlé, avec les chiffres dans la bonne police.",
                "Une feuille d'essai imprimée à 100 % et mesurée à la règle.",
                "Liste CSV ou feuille de suivi téléchargée.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Dessiner un billet de tombola sans logiciel",
        "resumo": "Pas de logiciel de dessin ? Créez votre billet dans l'éditeur du site : textes, formes, talon et numéro. Partez d'une page vierge ou d'un exemple.",
        "seccoes": [
            {"titulo": "Quand l'éditeur est le bon choix", "paragrafos": [
                "L'{editor} s'adresse à celui qui a besoin d'un billet dans quelques jours sans vouloir apprendre un logiciel de dessin. Vous travaillez dans le navigateur, à la souris ou au doigt, et le résultat passe directement dans le générateur comme votre modèle.",
                "Si vous avez déjà un dessin Canva qui vous plaît, inutile de passer par l'éditeur : exportez-le en PDF et envoyez-le. Si vous voulez seulement écrire le titre et les lots dans une mise en page toute faite, la galerie de {modelos:modèles prêts à l'emploi} est plus rapide. L'éditeur se situe entre les deux : vous placez chaque élément où vous voulez, sans rien installer.",
            ]},
            {"titulo": "Partir d'une page vierge ou d'un exemple", "paragrafos": [
                "Le bouton {t:web_editor_modelo} affiche un billet complet : nom de l'association et lieu, titre, deux lots, la date du tirage, le numéro à sa place et un talon pour le vendeur. Ce sont des textes d'exemple à remplacer. Pour la plupart des tombolas, il est plus simple de modifier celui-ci que de partir de zéro.",
                "Si vous préférez une page vierge, il n'y a que quelques éléments, et ils suffisent :",
            ], "lista": [
                "{t:web_editor_texto}, avec taille, couleur, gras et alignement.",
                "{t:web_editor_retangulo}, pour les cadres et les bandeaux de couleur.",
                "{t:web_editor_linha}, par exemple pour marquer l'endroit où le talon se détache.",
                "{t:web_editor_numero}, le numéro d'exemple que le générateur remplacera.",
                "{t:web_editor_imagem}, pour un logo, en PNG ou JPG jusqu'à 1 Mo.",
            ]},
            {"titulo": "Le numéro et le talon", "paragrafos": [
                "Une règle est importante. Le numéro 0001 apparaît une fois, ou deux fois si le billet a un talon. Avec un talon, le même numéro figure des deux côtés : l'un reste chez le vendeur, l'autre part avec l'acheteur. Le jour du tirage, c'est ce qui permet de trancher.",
                "Les autres textes ne doivent pas contenir de suites comme 0123, car le générateur les prendrait pour le numéro du billet. Les dates ne posent pas de problème. Dans un numéro de téléphone, un groupe isolé commençant par zéro, comme le 000 de « 06 000 123 45 », est refusé : écrivez le numéro sans espaces.",
            ]},
            {"titulo": "Disposer les éléments", "paragrafos": [
                "Glissez chaque élément à sa place. Si quelque chose est caché derrière un rectangle, utilisez {t:web_editor_frente}. Pour répéter une ligne de lot, utilisez {t:web_editor_duplicar} et ne changez que le texte. En cas d'erreur, il y a {t:web_editor_desfazer} et {t:web_editor_refazer}. Vous pouvez aussi choisir la couleur de fond, faire pivoter un texte de 90 degrés (pratique sur un talon étroit) et modifier la taille du billet.",
                "Un conseil pratique : peu de couleurs et de gros caractères. Un billet de tombola se lit dans la main, souvent à la hâte. Mettez le lot principal en valeur, rendez la date bien visible et laissez de l'espace autour du numéro.",
            ]},
            {"titulo": "Passer au générateur", "paragrafos": [
                "Quand vous êtes satisfait, cliquez sur {t:web_galeria_usar}. La mise en page devient votre modèle, les chiffres sont prêts, et il ne reste qu'à {criar:choisir les numéros}. Ensuite, c'est comme pour n'importe quelle tombola : plage, préfixe si vous voulez, traits de coupe, aperçu et PDF.",
                "Imaginons qu'une classe veuille 200 billets. Vous créez le billet avec talon, choisissez de 1 à 200, vérifiez la feuille dans l'aperçu et générez. Si 5 billets tiennent par feuille, vous imprimez 40 feuilles. Si 8 tiennent, vous en imprimez 25.",
                "Avant d'imprimer le tout, imprimez la première feuille à 100 %, découpez un billet et vérifiez que la taille vous convient et que le petit texte se lit. C'est le moment de revenir à l'éditeur, pas après avoir découpé les 40 feuilles.",
            ]},
            {"titulo": "Ce qu'il faut écrire sur un billet", "paragrafos": [
                "L'éditeur ne vous impose rien, il est donc utile d'avoir une liste à côté de vous pendant la création. Sur la partie remise à l'acheteur, indiquez qui organise, le titre de la tombola, le prix, les lots, la date, l'heure et le lieu du tirage, ainsi que le numéro. Si l'autorisation comporte un numéro, imprimez-le aussi ; demandez à l'autorité locale ce que le billet doit mentionner.",
                "Sur le talon, l'essentiel est le numéro et un espace vide pour noter à la main le nom et le contact de l'acheteur. Tracez deux longues lignes pour cela. Laissez une marge entre les textes et le bord du billet, afin qu'une découpe un peu de travers n'emporte pas des lettres.",
            ]},
            {"titulo": "Garder le dessin pour plus tard", "paragrafos": [
                "Lorsque le service le permet, le bouton {t:web_editor_partilhar} copie un lien vers votre dessin. Il reste disponible 90 jours, sans les images, et toute personne qui a le lien peut l'ouvrir : n'y mettez donc aucune donnée personnelle. C'est une bonne manière de demander à un collègue de relire les textes.",
                "Si le tirage est important, lisez aussi le {graficas:guide d'impression chez un imprimeur} : quelques vérifications sur les marges et la découpe peuvent éviter une réimpression.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Modèles de tombola prêts à l'emploi, sans Canva",
        "resumo": "{desenhos} dessins de billets avec talon sont prêts dans le générateur. Choisissez-en un, saisissez titre, lots et date, puis imprimez un PDF numéroté.",
        "seccoes": [
            {"titulo": "Un dessin fini, rien à exporter", "paragrafos": [
                "Créer un billet à partir de rien prend du temps, et réussir le talon en prend encore plus. C'est pourquoi le générateur fournit {desenhos} dessins originaux, avec talon et numéro déjà en place. Vous n'avez besoin ni de Canva, ni d'un PDF exporté, ni d'un fichier de chiffres : la galerie s'en charge.",
                "Il existe des dessins pour Noël, Pâques, le carnaval, les fêtes d'été et les vendanges, d'autres pour les écoles, les pompiers et le football, et quelques-uns plus neutres, comme Gala ou Minimalista. Vous pouvez tous les voir sur la page des {modelos:modèles de tombola}.",
            ]},
            {"titulo": "Ouvrir la galerie et choisir", "paragrafos": [
                "Dans le {criar:générateur de tombolas}, cliquez sur {t:web_galeria}. Parcourez les dessins et choisissez celui qui convient à l'occasion. Pensez aussi à votre imprimante : les fonds clairs consomment moins d'encre, et en noir et blanc, un dessin très contrasté se défend mieux.",
            ]},
            {"titulo": "Renseigner vos informations", "paragrafos": ["Chaque dessin demande seulement quelques éléments :"], "lista": [
                "{t:web_galeria_titulo} : par exemple, « Tombola de Noël ».",
                "{t:web_galeria_organizacao} : l'association, la classe ou la paroisse.",
                "{t:web_galeria_premios} : de 3 à 10 cases, selon le choix fait dans {t:web_galeria_n_premios}.",
                "{t:web_galeria_data} : choisie dans le calendrier ou saisie à la main.",
                "Le prix du billet et le numéro d'autorisation, si vous voulez qu'ils figurent sur le billet.",
            ]},
            {"titulo": "Date, lots et caractères", "paragrafos": [
                "La date peut s'afficher au format de votre langue, précédée d'un petit texte comme « Tirage le ». Tous les lots partagent la même taille de caractères, qui diminue quand il y en a beaucoup ou qu'ils sont longs : restez donc bref, « Panier de Noël » se lit mieux qu'une phrase. Les textes peuvent être en alphabet latin, grec ou cyrillique, et aussi en chinois, japonais ou coréen. En hindi, en arabe ou en hébreu, un avertissement s'affiche, car les dessins ne contiennent pas ces caractères.",
                "Le numéro d'autorisation est facultatif et s'imprime en petits caractères. Le site ne le vérifie pas : demandez à l'autorité locale ce que le billet doit mentionner.",
            ]},
            {"titulo": "Combien de billets par feuille", "paragrafos": [
                "{t:web_galeria_tamanho} propose trois choix. Avec 5 par feuille A4, chaque billet mesure environ 189 × 54 mm, assez grand pour écrire un nom et un téléphone sur le billet. Avec 8, ils font environ 98 × 70 mm, et avec 10 environ 98 × 56 mm, ce qui économise du papier.",
                "Pour 500 billets : 100 feuilles à 5 par feuille, 63 à 8 et 50 à 10. Pour une petite tombola, la différence est faible ; pour une grande, elle mérite réflexion.",
                "Un détail si vous choisissez 8 par feuille : le maximum de numéros par fichier doit être un multiple de 8, et la valeur habituelle, 300, n'en est pas un. Le site le signale et propose 296.",
            ]},
            {"titulo": "Du dessin au PDF", "paragrafos": [
                "Vérifiez l'aperçu et, quand tout est correct, cliquez sur {t:web_galeria_usar}. Le dessin devient votre billet, exactement comme si vous aviez envoyé votre propre PDF. Choisissez ensuite {t:de} et {t:ate}, un préfixe si vous vendez par carnets, {t:web_marcas} si vous découpez, le nom des fichiers, puis {t:gerar}.",
                "Si vous laissez les champs de texte vides, le site demande si vous voulez utiliser le texte d'exemple. Lisez bien cette question : personne ne veut imprimer 500 billets avec des lots inventés.",
                "À l'impression, choisissez « Taille réelle » ou 100 %. Pour des billets qui seront glissés dans une poche, un papier de 160 g/m² résiste mieux qu'un papier ordinaire ; vérifiez ce qu'accepte votre imprimante.",
            ]},
            {"titulo": "Un exemple de bout en bout", "paragrafos": [
                "Le comité d'une fête de quartier veut vendre 400 billets à 1 euro, avec un panier garni, un jambon et une bouteille de vin comme lots. Il ouvre la galerie, choisit Arraial, saisit le titre et le nom du comité, les trois lots, la date du dernier jour de la fête et le prix. Il choisit 5 billets par feuille.",
                "Après avoir utilisé le dessin, il demande les numéros de 1 à 400, active les traits de coupe et nomme les fichiers « Arraial ». On obtient 80 feuilles en deux PDF, le premier de 300 numéros et le second de 100, dans un ZIP. Il imprime, découpe une feuille à la fois et remet à chaque vendeur un carnet de 20 billets, en notant sur la feuille de suivi qui a quel carnet.",
            ]},
            {"titulo": "Si la galerie ne suffit pas", "paragrafos": [
                "Les dessins prêts à l'emploi permettent de modifier le texte, la couleur des numéros et d'ajouter un logo, mais pas de déplacer les éléments. Si vous en avez besoin, utilisez l'{editor} pour créer le vôtre, ou faites-le dans le logiciel de votre choix et envoyez le PDF.",
                "Une fois les billets prêts, une {cartaz:affiche} avec les mêmes lots et la même date aidera à les vendre.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Numéroter des milliers de billets sans recopier les pages",
        "resumo": "Comment numéroter 5000 billets ou plus : fichiers séparés, calcul des feuilles, séries pour les vendeurs, découpe, suivi des ventes et imprimeur.",
        "seccoes": [
            {"titulo": "Le problème des grandes tombolas", "paragrafos": [
                "Avec cinquante billets, on peut encore écrire les numéros à la main. Avec 5000, dupliquer des pages dans un logiciel de dessin et modifier chaque numéro prend des heures, et un seul moment d'inattention suffit à créer deux billets identiques. Le jour du tirage, deux détenteurs pour un même numéro, c'est le pire qui puisse arriver.",
                "Le générateur fait l'inverse : il dessine le billet une seule fois et inscrit chaque numéro à sa place. Il accepte jusqu'à {max_numeros} numéros par demande.",
            ]},
            {"titulo": "Préparer la demande", "paragrafos": [
                "Dans le {criar:générateur de tombolas}, envoyez le modèle en PDF et le fichier des chiffres, ou choisissez un dessin de la galerie. Saisissez ensuite 1 dans {t:de} et 5000 dans {t:ate}. Vérifiez {t:algarismos} : avec 4, le premier billet affiche 0001 et le dernier 5000. Si vous voulez cinq chiffres sur chaque billet, saisissez 5.",
                "Avant de générer, le récapitulatif sous les champs indique combien de numéros, de PDF et de feuilles vous allez obtenir. C'est l'endroit idéal pour repérer un zéro en trop.",
            ]},
            {"titulo": "Combien de feuilles et de fichiers", "paragrafos": [
                "Le nombre de feuilles dépend du nombre de billets qui tiennent sur chacune. Pour 5000 billets :",
            ], "lista": [
                "5 par feuille : 1000 feuilles.",
                "8 par feuille : 625 feuilles.",
                "10 par feuille : 500 feuilles.",
            ]},
            {"titulo": "Pourquoi plusieurs PDF", "paragrafos": [
                "Par défaut, {t:modo_varios} est sélectionné, avec un maximum de 300 numéros par fichier. Avec 5000 billets et 5 par feuille, on obtient 17 fichiers : seize de 300 numéros et un dernier avec les 200 derniers, de 4801 à 5000. La numérotation se poursuit d'un fichier à l'autre, et l'ensemble se télécharge dans un ZIP.",
                "Les petits fichiers sont pratiques : donnez-en un à chaque bénévole, ne réimprimez que celui qui a bloqué l'imprimante et ouvrez chacun sans attendre. Si votre imprimeur préfère un document unique, choisissez {t:modo_unico}. Le maximum par fichier doit être un multiple des billets par feuille ; sinon, le site le signale et propose une valeur.",
                "Pour le temps : lors de nos mesures sur l'hébergement actuel, 5000 numéros étaient prêts en une dizaine de secondes. Cela peut prendre plus longtemps, car le serveur ne traite qu'une génération à la fois et quelqu'un peut être passé avant vous.",
            ]},
            {"titulo": "Des séries pour plusieurs vendeurs", "paragrafos": [
                "Dans {t:web_prefixos}, saisissez par exemple A-, B-, C-. Chaque série reprend la plage et a ses propres PDF : A-0001, B-0001, C-0001. Attention aux calculs : trois séries de 1 à 1000 font 3000 billets. Le préfixe accepte les lettres, l'espace, le point, le tiret et la barre oblique, jusqu'à 6 caractères, sans chiffres.",
                "Si vous préférez une numérotation continue, ne mettez pas de préfixe et répartissez des plages : 1 à 100 pour une personne, 101 à 200 pour une autre. Le tirage en sera plus simple ensuite.",
            ]},
            {"titulo": "Découper sans mélanger", "paragrafos": [
                "Activez {t:web_marcas} si votre modèle ne comporte qu'un billet : le générateur espace les billets et trace de petits traits dans les marges pour la massicot. Il faut au moins 3 mm de marge.",
                "Les numéros suivent l'ordre de lecture de chaque feuille : la première contient 0001 à 0005, la deuxième 0006 à 0010. Si vous coupez une pile entière d'un coup, chaque tas aura des numéros de cinq en cinq. Pour obtenir des carnets consécutifs, découpez une feuille à la fois, ou prévoyez du temps pour remettre les tas dans l'ordre.",
            ]},
            {"titulo": "Une feuille d'essai évite de gâcher une rame", "paragrafos": [
                "Avant d'imprimer des centaines de feuilles, imprimez la première et la dernière. Mesurez un billet, découpez-le, lisez le numéro sur le talon et sur la partie principale, et vérifiez que l'imprimante n'a rien rogné près du bord. Confirmez aussi que le dernier fichier se termine sur le numéro demandé.",
                "Gardez le ZIP jusqu'au tirage. Si une liasse est mouillée ou perdue, vous réimprimez seulement le fichier de cette plage, sans tout générer à nouveau et sans créer de numéros en double.",
            ]},
            {"titulo": "Contrôler et confier à l'imprimeur", "paragrafos": [
                "Téléchargez la liste avec {t:web_exportar_csv} et la {t:web_folha_controlo}, qui contient 36 billets par page. Avec des séries et des numéros ignorés, les deux suivent la même demande.",
                "Pour un imprimeur, le bouton {t:web_ficha_descarregar} crée un récapitulatif de commande à compléter et à envoyer avec les PDF. La numérotation y figure déjà : précisez-le pour qu'on ne la refasse pas. Demandez une épreuve et vérifiez qu'elle s'imprime à 100 %.",
                "Pour ceux qui produisent beaucoup de lots à partir de leur propre programme, l'{api:API publique} est disponible.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Tombolas avec le logo et les couleurs de votre club",
        "resumo": "Mettez le logo sur chaque billet, changez la couleur des numéros et distinguez les séries par couleur. Compatible avec Canva, la galerie ou l'éditeur.",
        "seccoes": [
            {"titulo": "Pourquoi c'est utile", "paragrafos": [
                "Dans une petite ville, trois tombolas peuvent circuler la même semaine. Un billet avec l'écusson du club et les couleurs de la maison se reconnaît avant qu'on lise le numéro, et inspire davantage confiance à l'acheteur.",
                "Vous n'avez pas besoin de refaire votre dessin pour cela. Le générateur applique la couleur et le logo par-dessus le modèle que vous avez déjà, sans déplacer les numéros. Le modèle peut venir de Canva, de la galerie ou de l'{editor}.",
            ]},
            {"titulo": "La couleur des numéros", "paragrafos": [
                "À l'étape des numéros se trouve le champ {t:web_cor_numeros}. Choisissez une couleur et tous les numéros s'imprimeront dans cette couleur au lieu de l'originale. Cela fonctionne avec tout modèle, y compris les feuilles déjà composées.",
                "Choisissez une teinte foncée. Le jaune ou l'orange pâle sur fond blanc se lisent mal, surtout le soir pendant une fête. Si la couleur du club est claire, utilisez-la dans le dessin et gardez les numéros foncés.",
            ]},
            {"titulo": "Le logo", "paragrafos": [
                "Le champ {t:web_logotipo} apparaît lorsque le modèle ne comporte qu'un billet répété sur la feuille. C'est le cas des dessins de la galerie, de l'éditeur et de nombreux modèles Canva. Il accepte les PNG ou JPG jusqu'à 2 Mo, et le PNG conserve la transparence, donc un écusson sans fond rendra mieux.",
                "Dans {t:web_logo_posicao}, l'option {t:web_precario_auto} cherche un emplacement où l'écusson ne recouvre pas le numéro ; vous pouvez aussi choisir un coin. Réglez la taille dans {t:web_logo_tamanho}, entre 10 % et 40 % de la hauteur du billet. Le logo figure sur tous les billets, pas seulement sur le premier.",
                "Si votre PDF contient déjà plusieurs billets par page, le champ n'apparaît pas. Dans ce cas, ajoutez l'écusson au dessin avant l'export, ou exportez un seul billet et laissez le générateur composer la feuille.",
            ]},
            {"titulo": "Une couleur par série", "paragrafos": [
                "Si vous vendez des carnets différents, saisissez les préfixes dans {t:web_prefixos}, par exemple A- et B-, puis activez {t:web_cor_serie}. Chaque série a sa couleur, pour le préfixe comme pour les chiffres. Dans ce cas, la couleur de la série l'emporte sur la couleur des numéros.",
                "C'est utile pour distinguer les billets adultes et enfants, deux sections du club ou deux tirages le même jour. La personne au stand voit tout de suite à quelle série appartient le talon qu'elle tient en main.",
            ]},
            {"titulo": "Vérifier avant d'imprimer", "paragrafos": [
                "Cliquez sur {t:previa} après chaque modification. Vérifiez que l'écusson ne cache ni le numéro, ni le prix, ni la date. Si un numéro est recouvert, le site vous prévient : changez de coin ou réduisez la taille. Une petite image agrandie devient floue sur le papier, utilisez donc le fichier d'origine et non une capture d'écran d'un réseau social.",
                "Si vous imprimez en noir et blanc, anticipez le résultat : deux couleurs différentes peuvent donner le même gris. Dans ce cas, fiez-vous au préfixe, et non à la couleur, pour distinguer les séries.",
            ]},
            {"titulo": "Trois exemples", "paragrafos": [
                "Un club de football aux maillots bleus choisit un dessin clair de la galerie, des numéros bleu marine et l'écusson dans le coin supérieur droit. Cela fait 800 billets, 160 feuilles à 5 par feuille, tous avec la même allure.",
                "Une école vend des billets pour sa fête et pour le voyage de fin d'année. Elle utilise le même modèle, les préfixes F- et P-, une couleur par série et le logo de l'association de parents. Au stand, personne ne confond les carnets, et l'argent de chaque opération est compté séparément.",
                "Une paroisse a déjà son dessin réalisé dans Canva, avec le vitrail de l'église. Elle ne veut rien changer à la mise en page : elle choisit seulement un rouge foncé pour les numéros, identique à celui du titre, et génère.",
            ]},
            {"titulo": "Ce qui reste enregistré", "paragrafos": [
                "Le logo sert à générer et suit les mêmes règles que les autres fichiers de la session : il quitte le serveur avec {t:limpar} ou après {min} minutes d'inactivité. Le lien copié contient la couleur choisie, mais jamais le logo.",
                "Il existe aussi une case facultative, {t:web_assinatura}, désactivée par défaut. Si vous préférez un billet ne portant que le nom du club, laissez-la décochée.",
                "Pour annoncer la tombola avec la même image, réalisez une {cartaz:affiche} et utilisez-y aussi l'écusson, pour que les gens le reconnaissent tout de suite. Ensuite, {criar:générez vos billets}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "Quel prix fixer pour la tombola ? Faites les calculs d'abord",
        "resumo": "Calculez les recettes, le bénéfice et les billets nécessaires pour couvrir les frais avant d'imprimer, avec des exemples et une marge pour les invendus.",
        "seccoes": [
            {"titulo": "La question qu'on oublie", "paragrafos": [
                "On choisit un lot, on décide « on vend à 2 euros » et on imprime les billets. Ce n'est qu'à la fin qu'on se rend compte qu'il fallait en vendre presque tous pour payer le lot. Le {calculadora} répond avant : combien de billets il faut vendre pour ne pas perdre d'argent, et ce qui reste si tout se passe bien.",
                "Tous les calculs se font dans votre navigateur. Aucun de ces chiffres n'est envoyé au serveur, et vous pouvez choisir la devise.",
            ]},
            {"titulo": "Ce qu'il faut renseigner", "paragrafos": [
                "Cinq champs sont à remplir :",
            ], "lista": [
                "{t:web_calc_custo_premios} : ce que vous paierez pour les lots. Les lots offerts comptent pour zéro.",
                "{t:web_calc_outros_custos} : impression, papier, autorisation, location du stand.",
                "{t:web_calc_preco_bilhete} : le prix que vous envisagez de demander.",
                "{t:web_calc_n_bilhetes} : le nombre de billets que vous mettrez en vente.",
                "{t:web_calc_percentagem} : la part que vous pensez vendre.",
            ]},
            {"titulo": "Un exemple chiffré", "paragrafos": [
                "Une association dépense 250 euros en lots et 50 euros en impression et autorisation. Elle prévoit 500 billets à 2 euros. Les frais s'élèvent à 300 euros. Si tout se vend, les recettes sont de 1000 euros et le bénéfice de 700. Il suffit de 150 billets pour couvrir les frais.",
                "Passons à la version prudente. Si elle vend 70 %, cela fait 350 billets, 700 euros de recettes et 400 euros de bénéfice. C'est ce chiffre qu'il faut retenir pour promettre quelque chose, comme du nouveau matériel ou un voyage. Tout le reste est un bonus.",
            ]},
            {"titulo": "Quand les comptes ne tombent pas juste", "paragrafos": [
                "Autre cas : 600 euros de lots, 50 euros d'autres frais et 500 billets à 1 euro. Si tout se vend, cela rapporte 500 euros et coûte 650. La calculatrice signale la perte au lieu de laisser passer un nombre négatif. Pour couvrir les frais, il faudrait 650 billets, plus qu'il n'y en a.",
                "Il y a trois solutions : monter le prix à 2 euros (325 billets suffisent), réduire le coût des lots ou demander aux commerçants de la région de les offrir. Essayez chacune ; les résultats changent pendant que vous tapez.",
            ]},
            {"titulo": "Choisir le prix", "paragrafos": [
                "Le bon prix est celui que les gens acceptent de payer sans trop réfléchir dans ce lieu. Un euro se vend vite, mais suppose beaucoup de monde. Cinq euros demandent un lot qui fasse envie. Pensez aussi à la monnaie : des prix ronds évitent les erreurs au stand.",
                "Pour le nombre de billets, comptez les vendeurs et le temps disponible. Dix personnes qui vendent chacune 40 billets, cela fait 400, et non 2000. Imprimer en excès coûte du papier et laisse davantage de numéros sans propriétaire au tirage.",
            ]},
            {"titulo": "Les frais qu'on oublie", "paragrafos": [
                "Les calculs sont presque toujours faussés par le bas. Outre les lots, pensez au papier, à l'encre ou à la facture de l'imprimeur, à l'autorisation ou à la déclaration lorsqu'elle est exigée, et à toute commission de paiement éventuelle. Additionnez-les dans {t:web_calc_outros_custos}.",
                "Un lot offert ne coûte rien, mais il faut convenir de qui le remet et jusqu'à quand. Si le don tombe à l'eau, c'est l'association qui doit l'acheter : refaites donc un second calcul avec ce montant inclus.",
                "Comparez aussi plusieurs scénarios avant de décider. Avec les 300 euros de frais de l'exemple, 500 billets à 1 euro vendus à 70 % laissent 50 euros. À 2 euros, avec le même pourcentage, ils laissent 400. Si vous pensez ne vendre que la moitié à 2 euros, il reste 200, soit tout de même quatre fois plus.",
            ]},
            {"titulo": "Après la vente : vérifier l'argent", "paragrafos": [
                "Sur la même page, la section {t:web_reconciliar_titulo} compare l'argent remis avec ce qui était attendu. Saisissez le prix, le nombre de billets vendus par la personne et la somme remise. Si elle a vendu 40 billets à 2 euros, on attend 80 euros ; si elle remet 76 euros, il en manque 4.",
                "Faire ce contrôle vendeur par vendeur, au moment de la remise, évite de chercher l'écart à la fin, quand plus personne ne s'en souvient.",
            ]},
            {"titulo": "De la calculatrice aux billets", "paragrafos": [
                "Quand les chiffres vous conviennent, le bouton de création des billets vous mène au {criar:générateur} avec la plage déjà renseignée. Là, si vous remplissez {t:web_preco_cada}, vous revoyez ce que rapporte la tombola.",
                "La calculatrice n'intègre pas les impôts et ne connaît pas les règles de votre commune. Pour une grande tombola, parlez à la personne qui tient les comptes de l'association et confirmez l'autorisation.",
                "Notez les chiffres utilisés avec le procès-verbal ou les comptes. L'année suivante, vous saurez combien vous avez dépensé, combien de billets vous avez mis en vente et combien vous en avez réellement vendus, et le pourcentage ne sera plus une supposition. Si la première année vous en avez vendu 310 sur 500, commencez la deuxième avec 60 %.",
            ]},
        ],
    },
    "qr": {
        "titulo": "Code QR de vérification sur chaque billet de tombola",
        "resumo": "Ce que confirme le QR du générateur quand on le scanne, ce qu'il ne confirme pas, comment l'activer et éviter les contestations à l'entrée et au tirage.",
        "seccoes": [
            {"titulo": "Ce que c'est", "paragrafos": [
                "Le générateur peut placer un code QR dans un coin de chaque billet. Chaque code est différent et signé : il associe la tombola, la série et le numéro. En le scannant avec l'appareil photo d'un téléphone, on ouvre une page simple qui indique à quelle tombola et à quel numéro il correspond, et si le code est valide.",
                "Si quelqu'un invente un numéro ou modifie le contenu du code, la signature ne correspond plus et la page indique que le code n'est pas valide ou qu'il a été modifié. Aucune application ni matériel spécial n'est nécessaire.",
            ]},
            {"titulo": "Ce qu'il ne confirme pas", "paragrafos": [
                "Soyez clair avec tout le monde. La page n'indique ni que le billet a été payé, ni qu'il a gagné : cela reste du ressort de l'organisateur. Un billet copié ou refait par quelqu'un d'autre affiche le même code, donc le QR ne permet pas à lui seul de trancher qui a raison.",
                "En cas de doute, c'est le talon et le registre des ventes qui permettent de trancher : qui a pris ce numéro, quand il a payé et à qui. Le QR aide à confirmer les données du billet, mais il ne remplace pas ce registre.",
            ]},
            {"titulo": "Comment l'activer", "paragrafos": [
                "Dans le {criar:générateur de tombolas}, choisissez le modèle et les numéros comme d'habitude. Si le modèle ne comporte qu'un billet répété sur la feuille, la case {t:web_qr} apparaît parmi les options. Cochez-la. Dans {t:web_qr_posicao}, l'option {t:web_precario_auto} évite les numéros ; vous pouvez aussi choisir un coin et modifier {t:web_qr_tamanho}. Vérifiez toujours l'aperçu, pour que le code ne cache rien d'important.",
                "Il a une limite propre : jusqu'à {max_qr} numéros par demande avec QR, soit moins que les {max_numeros} possibles sans. Si la case n'apparaît pas, c'est que le modèle comporte déjà plusieurs billets par page, ou que l'option n'est pas activée sur le service.",
            ]},
            {"titulo": "L'identifiant de la tombola", "paragrafos": [
                "Lorsque vous activez le QR, le champ {t:web_qr_id} se remplit de huit caractères. Il apparaît sur la page ouverte par le code et distingue votre tombola des autres qui portent le même nom : il existe beaucoup de « tombolas de Noël ».",
                "Publiez-le sur l'affiche ou sur les réseaux de l'association, pour que les acheteurs puissent comparer. Une concordance prouve seulement que la tombola est la même, pas que le billet est authentique. Gardez-le aussi pour vous : pour réimprimer la même tombola, il faut utiliser le même identifiant.",
            ]},
            {"titulo": "Tester avant d'imprimer tout", "paragrafos": [
                "Imprimez une feuille à 100 % et scannez deux ou trois codes avec des téléphones différents. S'ils sont difficiles à lire, agrandissez le QR ou déplacez-le vers une zone à fond clair. Le papier brillant et le manque de lumière gênent la lecture.",
                "Vérifiez que le numéro de la page est bien celui imprimé sur le billet. Ce test ne prend qu'une minute et repère par exemple une vieille feuille mélangée aux nouvelles.",
            ]},
            {"titulo": "Comment s'en servir le jour J", "paragrafos": [
                "À une entrée très fréquentée, scannez les billets qui soulèvent un doute, et non tous. Comparez trois choses : le nom de la tombola, l'identifiant et le numéro. Recherchez ensuite le numéro sur votre feuille de suivi.",
                "Lorsque vous remettez un lot, demandez le billet, vérifiez le talon correspondant, et seulement ensuite le QR. Pour le tirage lui-même, il y a la {sorteio:page du tirage au sort}. Si deux billets portent le même numéro, tranchez d'après le registre des ventes, et non d'après celui qui montre son code le premier.",
            ]},
            {"titulo": "Réimprimer sans confusion", "paragrafos": [
                "Il arrive qu'un carnet manque, ou que l'imprimante abîme une feuille. Générez de nouveau seulement la plage manquante, avec le même nom de fichiers, les mêmes préfixes et le même identifiant. Ainsi, la page ouverte par le code dira toujours la même chose que celle des billets déjà distribués.",
                "Détruisez les feuilles abîmées. Deux billets identiques en circulation, c'est exactement la dispute que l'on voulait éviter, avec ou sans QR.",
            ]},
            {"titulo": "En avez-vous vraiment besoin ?", "paragrafos": [
                "Pour une tombola de classe de 100 billets vendus à des camarades et à la famille, le talon suffit largement. Le QR se justifie davantage lorsque les billets passent entre beaucoup de mains, sont vendus à des inconnus ou offrent un lot de valeur, et lorsqu'une personne doit les contrôler à l'entrée.",
                "Si vous l'utilisez, expliquez à vos vendeurs ce qu'il fait et ce qu'il ne fait pas. Une phrase suffit : il confirme les données du billet, pas le paiement. Ainsi, personne ne promet à l'acheteur davantage que cela.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "Un tirage de tombola que chacun peut vérifier",
        "resumo": "Comment tirer les numéros d'une tombola de façon reproductible : code public de drand, numéros invendus, plusieurs lots et lien pour vérifier le résultat.",
        "seccoes": [
            {"titulo": "Pourquoi naissent les soupçons", "paragrafos": [
                "Quelqu'un tire un papier dans un sac, le cousin du trésorier gagne, et certains n'y croient pas. Même quand tout a été honnête, ceux qui n'étaient pas là n'ont aucun moyen de le savoir. La solution n'est pas de demander la confiance, mais de faire un tirage qui puisse être refait.",
                "La page du {sorteio} fonctionne ainsi. Le résultat ne dépend que de quatre éléments : la plage de numéros, les numéros laissés de côté, le nombre de numéros à tirer et un code public du tirage. Avec les mêmes données, on obtient toujours les mêmes numéros, sur n'importe quel téléphone. Le calcul se fait dans le navigateur.",
            ]},
            {"titulo": "Le code public du tirage", "paragrafos": [
                "Si l'on pouvait choisir le code à sa guise, on pourrait en essayer plusieurs jusqu'à obtenir celui qui convient. Il faut donc ne connaître le code qu'après la clôture des ventes, et que personne ne puisse le contrôler.",
                "Nous suggérons drand, une source publique de nombres aléatoires qui publie une nouvelle valeur à intervalles réguliers. Le bouton {t:web_sorteio_drand} saisit une chaîne commençant par « drand: », suivie du numéro du tour et de sa valeur. Utiliser ce bouton connecte votre navigateur à un service externe, qui reçoit votre adresse IP.",
                "Le plus important est de l'annoncer à l'avance : « le tirage utilise drand samedi à 21 h, après la clôture des ventes ». Si vous saisissez un code à la main, il doit être impossible à contrôler pour quiconque.",
            ]},
            {"titulo": "Étape par étape", "paragrafos": ["Dans l'exemple, les numéros de 1 à 500 ont été mis en vente, quelques-uns ne se sont pas vendus, et il y a trois lots."], "lista": [
                "Saisissez 1 dans {t:de} et 500 dans {t:ate}.",
                "Dans {t:web_sorteio_quantos}, saisissez 3.",
                "Dans {t:web_saltar}, saisissez les numéros invendus, par exemple 13, 100-110.",
                "Montrez cette liste aux participants avant d'obtenir le code.",
                "À l'heure annoncée, cliquez sur {t:web_sorteio_drand}.",
                "Cliquez sur {t:web_sorteio_sortear} et lisez les numéros dans l'ordre où ils sortent.",
            ]},
            {"titulo": "Un lot à la fois", "paragrafos": [
                "Si vous voulez créer du suspense et tirer chaque lot à un moment différent, cochez {t:web_sorteio_premios}. Chaque lot a alors son propre code et se vérifie séparément. Le bouton {t:web_sorteio_ler_voz} lit le numéro à voix haute, ce qui aide dans une salle bruyante.",
                "Si la tombola comporte des séries, comme A- et B-, convenez à l'avance s'il y a un tirage par série. La page tire des numéros, non des lettres.",
            ]},
            {"titulo": "Un exemple d'annonce", "paragrafos": [
                "Affichez sur l'affiche et sur les réseaux une phrase de ce genre : « Ventes jusqu'à samedi 20 h. Tirage à 21 h, au siège, avec le code de drand obtenu à ce moment-là. Les numéros invendus sont exclus et la liste est affichée à l'avance. » Tout est convenu avant qu'il y ait un gagnant, et c'est ce qui donne sa force au résultat.",
            ]},
            {"titulo": "Ce que ce tirage ne fait pas", "paragrafos": [
                "Une page qui tire des numéros ne donne pas de valeur juridique à une tombola et ne remplace pas une autorisation. L'autorisation relève de l'autorité locale, qui peut exiger une autre méthode de tirage ou la présence de témoins. Convenez de la méthode avec elle avant de vendre.",
                "Elle ne sait pas non plus qui a acheté quoi. Des numéros entrent, des numéros sortent. La liste des personnes ayant payé reste la vôtre, sur la feuille de suivi ou dans le CSV. Avant de remettre un lot, vérifiez le talon avec le numéro.",
            ]},
            {"titulo": "Partager et vérifier", "paragrafos": [
                "Après le tirage, copiez ou partagez le lien avec {t:web_sorteio_partilhar}. Quiconque l'ouvre voit les mêmes données et le même résultat, même s'il n'était pas dans la salle. Publiez aussi la plage, la liste des numéros exclus et le code.",
                "Qui veut aller plus loin peut vérifier sur drand la valeur de cette ronde et refaire le calcul avec la méthode décrite sur la page elle-même, sans dépendre de ce site.",
                "Pour la cérémonie, vous pouvez aussi télécharger une {t:web_cartao_titulo}, avec le lot et le numéro gagnant, à projeter sur scène.",
            ]},
            {"titulo": "Que dire dans la salle", "paragrafos": [
                "Expliquez le tirage en trois phrases avant d'appuyer sur le bouton : voici les numéros vendus, le code provient d'une source qu'aucun organisateur ne contrôle, et chacun peut refaire le tirage chez lui avec le lien. Projetez ensuite l'écran ou montrez votre téléphone aux personnes proches.",
                "Ne refaites pas le tirage parce que le gagnant est absent. Ce qui est sorti est acquis. Écrivez dans le règlement, avant la vente, ce qui advient d'un lot que personne ne réclame et jusqu'à quand il peut être retiré. Pas encore de billets ? {criar:Créez-les ici}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Générateur de tombolas sans compte : ce qui est conservé",
        "resumo": "Pas d'inscription ni de mot de passe. Sachez ce qu'il advient de votre modèle, des PDF et de ce qui reste dans le navigateur, et comment tout effacer.",
        "seccoes": [
            {"titulo": "Sans inscription", "paragrafos": [
                "Pour créer des billets de tombola, il ne devrait pas être nécessaire de donner une adresse électronique. Le générateur n'a ni comptes ni mots de passe : vous ouvrez la page, envoyez vos fichiers, choisissez les numéros et téléchargez. Une école, une association ou un imprimeur l'utilisent de la même façon.",
                "L'absence de compte a une conséquence à connaître : le site ne conserve aucune archive à votre nom. Le PDF que vous téléchargez est votre copie. Conservez-le.",
            ]},
            {"titulo": "Ce qu'il advient de vos fichiers", "paragrafos": [
                "Le modèle et les chiffres sont placés dans une session temporaire sur le serveur, car c'est là que les PDF sont générés. Ils sont supprimés après {min} minutes d'inactivité, ou dès que vous cliquez sur {t:limpar}. Le site vous prévient lorsque la session est sur le point d'expirer et vous laisse continuer.",
                "Si vous fermez la page par erreur et revenez peu après dans le même navigateur, la session peut être reprise. Passé ce délai, envoyez de nouveau vos fichiers.",
            ]},
            {"titulo": "Tout effacer", "paragrafos": [
                "Le bouton {t:limpar} supprime le modèle, les chiffres et les fichiers générés, et réinitialise les champs. Il efface aussi la copie des chiffres conservée dans le navigateur. Utilisez-le lorsque vous travaillez sur un ordinateur partagé, comme celui de la mairie annexe, de la bibliothèque ou de l'école.",
                "Téléchargez d'abord vos PDF. Une fois effacés, ils ne peuvent plus être récupérés.",
            ]},
            {"titulo": "Ce qui reste dans votre navigateur", "paragrafos": [
                "Pour ne pas refaire le même travail, le navigateur retient la langue, le thème, les dernières valeurs du formulaire et peut garder le fichier des chiffres. Rien de tout cela ne passe par un compte.",
                "Si vous cliquez sur {t:web_guardados_guardar}, le modèle, les chiffres et les options sont enregistrés sous un nom dans la rubrique {t:web_guardados_titulo}, uniquement dans ce navigateur. Pour les transférer sur un autre appareil, vous pouvez demander un code : seuls le nom et les options voyagent, jamais les fichiers, et le code reste valable 90 jours.",
                "Deux types de liens conservent aussi quelque chose. {t:web_copiar_ligacao} place les numéros et les options dans l'adresse elle-même. Le partage d'un dessin de l'{editor}, lorsqu'il est disponible, le conserve 90 jours sans les images.",
            ]},
            {"titulo": "Ce que le site comptabilise", "paragrafos": [
                "Pour savoir si le service est utilisé, on enregistre des compteurs : visites, générations, téléchargements, langue, thème, type d'écran et code du pays. La politique indique que les adresses IP, les noms de fichiers et leur contenu ne sont pas conservés. L'adresse IP n'est utilisée qu'en mémoire, un instant, pour limiter les requêtes et freiner les abus, et l'hébergeur peut la consigner dans ses journaux techniques.",
                "La {privacidade:politique de confidentialité} fait foi. Lisez-la, surtout si vous représentez une école ou une structure soumise à ses propres règles de données.",
                "Dans les articles du blog, l'image de la vidéo provient de ce site. Le lecteur YouTube ne s'ouvre qu'après un clic, et à partir de là votre navigateur communique avec YouTube.",
            ]},
            {"titulo": "Travailler à plusieurs", "paragrafos": [
                "Sans comptes, le partage se fait par fichiers. Celui qui prépare la tombola envoie le PDF à celui qui imprime, et la liste CSV à celui qui enregistre les ventes. Pour qu'une autre personne refasse le travail, transmettez le modèle, le fichier des chiffres et le lien copié, qui contient les numéros et les options.",
                "Chaque onglet du navigateur a sa propre session : vous pouvez donc préparer deux tombolas différentes côte à côte sans que l'une remplace l'autre.",
            ]},
            {"titulo": "Les limites", "paragrafos": [
                "Gratuit et sans compte ne signifie pas illimité. Chaque fichier peut peser jusqu'à {upload_mb} Mo, chaque demande porter sur {max_numeros} numéros au maximum, le nombre de demandes par minute est plafonné et le serveur ne traite qu'une génération à la fois. Pour une utilisation normale d'une tombola, vous ne remarquerez presque rien.",
                "Si les données des acheteurs vous préoccupent, sachez que le générateur ne les demande pas. La liste des noms et des contacts vous appartient : elle reste dans le CSV ou sur papier. Traitez-la avec précaution, ne collectez que le nécessaire et détruisez-la quand elle ne sert plus.",
                "Une fois prêt, {criar:commencez ici}. Si vous avez des questions, consultez les {faq:questions fréquentes}.",
            ]},
            {"titulo": "Une routine pour un ordinateur partagé", "paragrafos": [
                "Dans le local d'une association, le même ordinateur sert à plusieurs personnes. Une courte routine évite que le travail de l'un se retrouve dans le travail de l'autre :",
            ], "lista": [
                "Générez les PDF et téléchargez le ZIP.",
                "Copiez les fichiers sur une clé USB ou envoyez-les à la personne qui va imprimer.",
                "Cliquez sur {t:limpar}.",
                "Supprimez le ZIP du dossier des téléchargements : il appartient à l'ordinateur, pas au site.",
            ]},
        ],
    },
}
