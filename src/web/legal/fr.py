"""Conditions, confidentialité et contact en français : traduction de `pt.py` (mêmes pages, sections, paragraphes et {marqueurs}). Sans relecture native ; le portugais prévaut."""
FRASES = {
    "responsavel_com": "Le service est géré par {nome}.",
    "responsavel_sem": "Le service est géré par son auteur, la personne qui le met en ligne.",
    "contacto_com": "Vous pouvez nous contacter à {email}.",
    "contacto_sem": "Il n'y a pas de contact public pour le moment.",
    "contacto_pagina_com": "Pour toute question, erreur ou suggestion, écrivez à {email}. Vous représentez une association, une mairie ou une imprimerie ? Écrivez-nous aussi.",
    "contacto_pagina_sem": "Il n'y a pas de contact public pour le moment. Vous pouvez laisser un commentaire sur le site ; les commentaires sont publics, n'y écrivez donc pas vos coordonnées.",
    "atualizado": "1er janvier 2027",
}

AVISO = ("Version provisoire, à revoir avec un appui juridique. Si quelque chose ici diffère de ce que fait le service, demandez-nous de le corriger. "
         "Il s'agit d'une traduction sans relecture native : en cas de différence, la version portugaise prévaut.")

TEXTOS = {
    "termos": {
        "titulo": "Conditions d'utilisation",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Ce qu'est ce service",
             "paragrafos": ["Le Générateur de tombolas crée des billets numérotés et d'autres supports pour les fêtes et les collectes, comme des listes de prix, des bons, des étiquettes, des affiches et des calendriers. Il a aussi une page pour tirer des numéros au sort. Il ne vend pas de billets, ne reçoit pas l'argent de la tombola et ne conserve pas de listes de participants. Le tirage n'a, à lui seul, aucune valeur légale.",
                            "{responsavel}"]},
            {"titulo": "L'organisateur de la tombola en est responsable",
             "paragrafos": ["Les tombolas, loteries et tirages sont soumis à des règles légales (par exemple des autorisations de la mairie et des règles pour les associations) qui varient "
                            "selon les cas. L'organisateur est seul responsable du respect de la loi, de l'encaissement et de la remise des lots. Ce service ne donne pas de conseil juridique."]},
            {"titulo": "Usage autorisé",
             "paragrafos": ["Le service est gratuit et pour un usage raisonnable. Il ne peut pas servir à produire des billets pour des fraudes ni à surcharger le serveur : il y a des limites "
                            "de taille des fichiers, de numéros par demande ({max_numeros}) et de demandes par minute, et une génération à la fois."]},
            {"titulo": "Vos fichiers",
             "paragrafos": ["Le modèle et les chiffres ne servent qu'à générer vos billets et sont effacés du serveur après {validade} minutes d'inactivité, ou quand vous cliquez sur « Tout effacer ». "
                            "Nous ne les utilisons pour rien d'autre. Ils restent à vous : il suffit d'avoir le droit d'utiliser ce que vous envoyez (images, polices, logos)."]},
            {"titulo": "Sans garantie",
             "paragrafos": ["Le service est fourni « tel quel », sans garantie d'être toujours disponible ni exempt d'erreurs. Vérifiez toujours les PDF avant d'imprimer (le service vérifie "
                            "les numéros générés, mais le contrôle final vous revient). Dans la mesure permise par la loi, nous ne répondons pas des pertes liées à l'usage du service."]},
            {"titulo": "Modifications",
             "paragrafos": ["Ces conditions peuvent changer ; la date de la dernière mise à jour est le {atualizado}. Si le service devient un jour payant, ce sera dit clairement avant de facturer."]},
            {"titulo": "Contact", "paragrafos": ["{contacto}"]},
        ],
    },
    "privacidade": {
        "titulo": "Politique de confidentialité",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Résumé",
             "paragrafos": ["Il n'y a ni comptes, ni publicités, ni outils de suivi tiers. Vos fichiers sont effacés du serveur en {validade} minutes. "
                            "Les statistiques d'utilisation ne sont que des chiffres agrégés."]},
            {"titulo": "Quelles données nous traitons",
             "paragrafos": ["Les fichiers que vous envoyez (modèle et chiffres) ne sont traités que pour générer les billets, restent dans un dossier temporaire du serveur et sont effacés après "
                            "{validade} minutes d'inactivité ou quand vous cliquez sur « Tout effacer »."
                            " Les textes que vous écrivez pour les billets, comme celui du verso, servent seulement à créer les PDF et sont supprimés avec eux ; ils n'entrent ni dans les statistiques ni dans les journaux, et celui du verso n'est pas non plus joint au code pour un autre appareil."
                            " Si vous mettez un texte différent sur chaque billet (des noms d'invités, par exemple), la colonne choisie est envoyée au serveur uniquement pour créer l'aperçu et le PDF. Elle est traitée en mémoire et n'est pas conservée une fois la réponse reçue : ni sur disque, ni dans les journaux, les statistiques ou les messages d'erreur.",
                            "Pour savoir comment le service est utilisé, nous enregistrons des comptages : combien de visites, générations et téléchargements, la langue et le thème choisis et le type d'écran. "
                            "Nous enregistrons aussi le pays de la visite (seulement le code, par exemple « PT »), que le réseau de l'hébergeur déduit de l'adresse IP ; nous ne conservons pas l'IP elle-même. Nous n'enregistrons jamais d'adresses IP, de noms de fichiers, le contenu des fichiers ni l'identification complète du navigateur.",
                            "L'adresse IP n'est utilisée qu'en mémoire, quelques instants, pour limiter le nombre de demandes par minute, et n'est pas conservée par nous. L'hébergeur "
                            "(Render, à Francfort, dans l'Union européenne) peut enregistrer des adresses IP dans ses journaux techniques.",
                            "Pour les badges, diplômes et marque-places, la liste des noms et les textes sont envoyés au serveur uniquement pour créer le PDF et ne sont pas conservés. Les comptages ne retiennent que le modèle choisi et le nombre approximatif de noms (par tranches)."]},
            {"titulo": "Dans votre navigateur",
             "paragrafos": ["Nous conservons dans votre navigateur (stockage local) vos préférences : la langue, le thème visuel, le mode clair ou sombre et les dernières valeurs du formulaire. "
                            "Pour ne pas refaire le travail d'une année à l'autre, le fichier des chiffres peut aussi être gardé dans votre navigateur (jamais sur notre serveur) ; « Tout effacer » le supprime. "
                            "Nous n'utilisons aucun cookie publicitaire ni de suivi.",
                            "Les tirages que vous faites sur la page du tirage (date, titre, numéros tirés et lien) sont gardés dans une liste dans votre navigateur, sur cet appareil uniquement et sans noms d’acheteurs ; vous pouvez les supprimer un par un ou tous sur la page.",
                            "Les vidéos du blog sont hébergées sur YouTube, qui appartient à Google. Le lecteur vidéo ne s’ouvre que lorsque vous cliquez sur la vidéo ; à partir de là, YouTube reçoit votre adresse IP et applique ses propres règles de confidentialité."]},
            {"titulo": '« Mes sauvegardes »',
             "paragrafos": ["Le bouton « Enregistrer pour la prochaine fois » enregistre le modèle, les chiffres et les options, sous le nom choisi, uniquement dans votre propre navigateur ; ils n'arrivent jamais sur notre serveur, et vous pouvez les supprimer à tout moment dans la même fenêtre.",
                            'Si vous demandez un code pour utiliser la même sauvegarde sur un autre appareil, seuls les options et le nom que vous lui avez donné (jamais les fichiers) restent sur le serveur, pendant 90 jours ; passé ce délai, le code cesse de fonctionner tout seul.']},
            {"titulo": "Base légale et conservation",
             "paragrafos": ["Nous traitons ces données au titre de l'intérêt légitime de fournir le service et de le sécuriser (RGPD, article 6, paragraphe 1, point f). Les fichiers durent quelques minutes ; "
                            "les comptages agrégés n'identifient personne."]},
            {"titulo": "Tableau des numéros",
             "paragrafos": ["Sur la page « Tableau des numéros », les numéros pris, les noms que vous écrivez et le nom de la tombola sont enregistrés uniquement dans votre navigateur (stockage local), jusqu'à ce que vous cliquiez sur « Tout effacer » ou effaciez les données de ce site ; certains navigateurs les effacent d'eux-mêmes après un certain temps sans visite. Nous ne les envoyons pas à notre serveur et ils n'entrent pas dans les statistiques.",
                            "Les noms ne quittent la page que lorsque vous les emportez : dans le fichier ou la liste que vous enregistrez, ou dans l'image, si vous choisissez de les afficher. Seuls des numéros passent au tirage. Ce sont les données d'autres personnes : il revient à l'organisateur de la tombola de ne les garder que le temps nécessaire et de ne les montrer qu'à qui de droit."]},
            {"titulo": "Cartes de bingo",
             "paragrafos": ["Sur la page « Cartes de bingo », les mots et le nom de la fête sont envoyés au serveur uniquement pour créer le PDF et n'y sont pas conservés. Les comptages ne retiennent que le type de bingo et le nombre de cartes, par tranches. Vos choix, les mots et ce qui est déjà sorti restent dans votre navigateur (stockage local), pour ne pas perdre la partie, jusqu'à ce que vous appuyiez sur « Recommencer » ou effaciez les données de ce site."]},
            {"titulo": "Feuilles d'organisation",
             "paragrafos": ["Sur les feuilles d'organisation (présences, tâches et qui apporte quoi), ce que vous écrivez est envoyé au serveur seulement pour créer le PDF et n'est pas conservé. Les comptages ne retiennent que la feuille choisie et si elle était vierge."]},
            {"titulo": "Plan de table",
             "paragrafos": ["Sur la page « Plan de table », les noms que vous collez, le nom du dîner et les tables ne sont enregistrés que dans votre navigateur (stockage local), jusqu'à ce que vous appuyiez sur « Tout effacer » ou effaciez les données de ce site. Nous ne les envoyons pas à notre serveur et ils n'entrent pas dans les statistiques. Les noms n'en sortent que si vous les imprimez. Ce sont les données d'autres personnes : ne les gardez que le temps nécessaire."]},
            {"titulo": "Vos droits",
             "paragrafos": ["Vous avez un droit d'accès, de rectification, d'effacement et d'opposition, et le droit d'introduire une réclamation auprès de votre autorité de protection des données (au Portugal, la CNPD, cnpd.pt). "
                            "Comme nous ne conservons aucune donnée qui vous identifie, il y a en pratique peu à consulter ou à effacer ; en cas de doute, contactez-nous."]},
            {"titulo": "Qui répond", "paragrafos": ["{responsavel}", "{contacto}"]},
            {"titulo": "Mise à jour", "paragrafos": ["Dernière mise à jour : {atualizado}."]},
        ],
    },
    "contacto": {
        "titulo": "Contact",
        "aviso": "",
        "seccoes": [
            {"titulo": "Écrivez-nous",
             "paragrafos": ["{contacto_pagina}",
                            "Si vous trouvez une erreur, dites-nous ce que vous avez fait et ce que vous attendiez ; n'envoyez pas votre modèle s'il contient des données personnelles."]},
        ],
    },
}
