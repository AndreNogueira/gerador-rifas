# Changelog (résumé en français)

Résumé traduit de `../CHANGELOG.md` : mêmes versions, sections et points, plus courts. Le texte complet est en portugais.

## 4.0.0 — 2026-12-19

- Vous pouvez désormais [faire le tirage](/sorteio), partager le résultat et télécharger la carte du gagnant.
- Vous pouvez désormais [créer l'affiche de la fête](/cartaz), en A4, A3 ou A2.
- Vous pouvez désormais [planifier un calendrier des activités](/calendario-de-atividades), prêt à imprimer.
- Vous pouvez désormais [enregistrer le modèle et les options sous un nom](/criar), dans « Mes sauvegardes ».
- Vous pouvez désormais [choisir le visuel de la tombola dans une galerie](/criar), sans ouvrir Canva.

### Nouveautés
- **[Guide « exemple résolu »](/exemplo-de-rifa-resolvido)** : nouvelle page avec un cas complet et inventé, du début à la fin — la tombola de Noël d'une école, avec l'objectif, le prix, le tirage, une série par classe, trois semaines de vente et le tirage, le tout avec des chiffres concrets.
- **[Guide « tombola ou autre méthode »](/rifa-ou-outra-forma-de-angariar-fundos)** : nouvelle page comparant une tombola à la vente de gâteaux, au financement participatif et à la cotisation extra — effort, rendement et reddition de comptes.
- **Lien de promotion sur la page de vérification du QR** : la page qui confirme le code d'un billet affiche désormais aussi un lien vers le site, invitant qui la consulte à créer sa propre tombola gratuitement.
- **Signature facultative sur le billet** : nouvelle case (désactivée par défaut) qui affiche l'adresse du site sur une petite ligne en bas de chaque billet, pour que quiconque le photographie ou le garde retrouve aussi le générateur.
- **Nouvelle page d’accueil** : `/` explique désormais le service ; le générateur passe à `/criar`, avec des redirections depuis les anciens liens.
- **Menu supérieur réorganisé** par catégories (Créer, Apprendre, Outils), sur toute la largeur de l’en-tête.
- **Avis sur les cookies** : la langue, le thème et le contraste sont désormais enregistrés via des cookies, avec un avis discret la première fois.
- **Calendrier d’activités** : nouvel outil pour planifier plusieurs jours de la semaine, chacun avec sa propre configuration.
- **Étiquettes numérotées avec modèle personnalisé** : taille et format au choix, numérotation automatique.
- **Blog** : page sur `/blog`, en 23 langues, avec un long article pour chacune des neuf vidéos de la chaîne. La vidéo ne se connecte à YouTube qu’après un clic dessus.
- **Affiche de la fête** : nouveau générateur en A4/A3/A2, avec le programme de la fête, une image de fond personnelle et un code QR (par exemple, vers le tarif).
- **Lire le numéro tiré à voix haute** : bouton sur la page du Tirage.
- **Carte du gagnant** : PDF avec le prix, le numéro tiré et le QR code de vérification.
- **Fiche de commande pour l’imprimeur** : PDF d’une page avec les spécifications du lot.
- **Message prêt pour WhatsApp** à l’acheteur, avec le numéro du billet et l’heure du tirage.
- **Réconciliation des ventes en espèces** dans la calculatrice de rentabilité.
- **Tombola à plusieurs lots**, chacun avec son propre code public vérifiable.
- **API : adhésion en libre-service** à des clés avec un petit quota, sans contacter le propriétaire.
- **API : callback à la fin du lot**, au lieu de simples consultations périodiques.
- **API : fenêtre de requêtes, clé d’idempotence, validation sans coût, bons et étiquettes par lot**.
- **Page de présentation de l'API** (`/api-publica`, liée dans le pied de page), expliquant à quoi elle sert et renvoyant vers la documentation Swagger, où une clé peut déjà être demandée.
- **Mes sauvegardes** : un nouveau bouton enregistre le modèle, les chiffres et toutes les options sous un nom, pour les réutiliser plus tard — tout reste dans le navigateur. Ce n'est que si vous demandez un code (valable 90 jours) pour transporter les options (pas les fichiers) vers un autre appareil que le serveur conserve ces options et le nom.
- **Clé d'API sans attendre personne :** la personne qui demande une clé reçoit un code et la récupère elle-même, une seule fois, après approbation. Sans compte ni e-mail.
- **Guides avec auteur et date :** chaque guide « comment faire » indique qui l'a écrit et quand il a été mis à jour.
- **Panneau du propriétaire :** tombolas générées par taille, robots comptés à part et alerte quand les générations échouent, même si la base de données est indisponible.
- **Partager le résultat du tirage :** un bouton envoie les numéros et le lien pour que chacun puisse les vérifier.
- **Feuille pour la mairie :** le guide du tirage décrit la méthode sur une feuille, à imprimer et joindre à la demande d'autorisation.
- **Combien de billets tiennent sur une feuille A4 :** le guide sur la quantité de billets propose un tableau avec plusieurs formats.
- **Canva et Word :** la FAQ explique comment numéroter des billets de tombola faits avec ces programmes.
- **Éditeur sur téléphone :** une liste permet de choisir n'importe quel élément du billet, sans devoir viser juste avec le doigt sur le dessin.
- **Billets plus petits :** dans la galerie, choisissez 5, 8 ou 10 billets par feuille A4 et voyez aussitôt combien de feuilles vous allez utiliser.
- **Prix et autorisation sur le billet :** deux champs facultatifs dans les dessins de la galerie. Le numéro d'autorisation s'imprime en petits caractères.
- **Combien vous allez récolter :** saisissez le prix de chaque billet et voyez le total, si vous les vendez tous.
- **Partir d'un dessin :** sur la page d'accueil, touchez un dessin pour ouvrir le générateur avec celui-ci déjà choisi.
- **Identifiant de la tombola dans le QR :** il distingue votre tombola d'autres portant le même nom. Gardez-le pour réimprimer la même tombola.
- **Citer un commentaire :** en commentant, vous pouvez nous autoriser à le citer. C'est facultatif et désactivé par défaut.
- **Modèles de billets de tombola à imprimer :** une nouvelle page avec les 25 dessins classés par occasion ; chacun ouvre le générateur avec le dessin déjà choisi.
- **Grille de tombola 100 cases :** une feuille A4 avec 100 cases, de 00 à 99 ou de 1 à 100, pour écrire à la main le nom de la personne qui prend chaque numéro. À la fin, elle mène au tirage.
- **Guide pour les imprimeurs :** une page pour celles et ceux qui impriment des tombolas pour leurs clients, de la commande à la livraison, reliée depuis la page d’accueil, l’API et la fiche de commande.
- **Numéroter par pile :** coupez ensemble les feuilles de chaque PDF et chaque tas de billets sort déjà dans l'ordre. Le choix se fait dans « Ordre des numéros ».
- **Feuille de remise des carnets :** indiquez le nombre de billets par carnet et téléchargez un PDF avec une ligne par carnet et de la place pour le vendeur, la date, les vendus, les rendus et le paraphe.
- **Tirer seulement parmi les billets vendus :** dans le [tirage](/sorteio), ouvrez la liste des billets ou collez les numéros et eux seuls participent. Les noms ne quittent pas votre appareil, et la personne qui reçoit le lien peut confirmer quelle liste a servi.
- **Tirage en plein écran :** à projeter à la fête. Dans le [tirage](/sorteio), le titre, un court compte à rebours et le numéro gagnant en très grand, un lot à la fois.
- **Numéroter de 2 en 2 et suffixe :** comptez de 2 en 2, de 5 en 5 ou avec un autre pas, et ajoutez un texte après les chiffres (0001-A). C'est dans « Pas de numérotation » et « Suffixe ».
- **[Badges, diplômes et marque-places](/crachas-e-certificados) :** collez une liste de noms et téléchargez un seul PDF A4 ; les noms longs rétrécissent et la liste n'est pas conservée.
- **Tableau des numéros libres et pris :** sur le [tableau](/quadro-de-numeros), marquez les numéros déjà pris, partagez une image avec les seuls numéros et, à la fin, tirez parmi les numéros pris. Les noms restent sur votre appareil.
- **Texte au verso du billet :** écrivez les règles, le retrait des lots ou les contacts dans « Texte au verso » et, après chaque feuille, le PDF contient celle du verso, prête à imprimer en recto verso.
- **Image du tirage :** dans le [tirage](/sorteio), créez une image carrée ou verticale du résultat pour les réseaux sociaux. Vos tirages sont gardés dans une liste sur cet appareil uniquement.
- **Reçu du billet en image :** dans le message pour l'acheteur, créez une image avec le nom de la tombola, le numéro et la date du tirage, à partager ou télécharger. Sans le nom de l'acheteur ni le prix, avec la mention qu'elle ne remplace pas le billet papier.
- **Tirer des noms au sort :** dans le [tirage](/sorteio), collez une liste de noms et lancez la roue, ou regardez les noms défiler si la liste est longue. Vous pouvez retirer les noms déjà sortis, et ils ne quittent pas votre appareil sans votre demande.
- **[Cartes de bingo et tirage](/cartoes-de-bingo) :** cartes de 75 ou 90 numéros, ou avec des mots, toutes différentes et en un seul PDF. Le jour venu, tirez les numéros en plein écran, avec la voix, et vérifiez la carte gagnante. Sans sommes d'argent.
- **Feuilles prédécoupées :** choisissez le format par ses dimensions, imprimez la page de test et corrigez le décalage de l’imprimante : chaque billet tombe sur sa carte.
- **Le tirage sur votre site :** dans le [tirage](/sorteio), « Mettre sur mon site » donne le code HTML pour afficher le résultat, ou un tirage vierge, sur la page de votre association. Sans cookies et sans rien enregistrer.
- **Code-barres sur le billet :** le numéro en Code 128, pour qu'un lecteur le saisisse à votre place, sur les modèles de la galerie et les étiquettes numérotées. Il ne remplace pas le QR de vérification.
- **Bracelets numérotés :** les étiquettes numérotées proposent la taille « Bracelet en papier » (19 × 256 mm, 10 par feuille A4), avec le bout à coller laissé blanc et le numéro bien visible.
- **[Feuilles d'organisation](/folhas-de-organizacao) :** remplissez à l'écran ou imprimez vierges les listes de présence, de tâches et « qui apporte quoi », en PDF A4.
- **Plan de table :** sur le [plan de table](/mapa-de-mesas), collez les noms, répartissez-les aux tables et imprimez le plan et la liste. Il prévient quand il manque des places, et les noms restent sur votre appareil.
- **Équipes, binômes et Père Noël secret :** dans le [tirage](/sorteio), collez les noms et formez des équipes ou des binômes, ou lancez le Père Noël secret avec des règles sur qui ne doit pas tomber sur qui. Chacun reçoit son lien et les noms ne vont pas sur notre serveur.
- **Invitation pour le téléphone et agenda :** sur l'[affiche de la fête](/cartaz), téléchargez une image carrée ou verticale et un fichier pour l'agenda Google, Apple ou Outlook.
- **Un nom sur chaque billet :** ouvrez une feuille de calcul en CSV et choisissez la colonne et la position : chaque ligne donne un billet. Les noms longs rétrécissent, les lignes en trop ou manquantes sont signalées et la liste n'est pas conservée.
- Au tirage, si vous avez annoncé une heure ou un tour drand, vous pouvez demander précisément celui-là, et le résultat affiche le tour et l’heure.

### Amélioré
- **Tutoriel et Aide unifiés** en une seule section.
- **Panneau d’administration** : tableau des enregistrements quotidiens paginé.
- **E-mails de rapport unifiés** ; plus de pays et de robots apparaissent nommés dans les statistiques.
- **Estimation des feuilles de papier** dans le résumé, avant de générer.
- **Avis sur la licence** à la première étape du générateur.
- **API : en-têtes de limite de requêtes** sur toutes les réponses.
- **Avertissement de session sur le point d'expirer** : à l'étape « Créer », un avis discret prévient quand il ne reste que quelques minutes avant expiration par inactivité, avec un bouton pour continuer sans perdre le travail.
- **Page d'accueil plus complète** : le fonctionnement en trois étapes, des cas d’usage reliés aux guides et un résumé de la FAQ.
- **Page d'accueil avec des images** : la feuille numérotée, un aperçu de chaque étape et des dessins de la galerie, dans la langue choisie. Les textes sont plus courts.
- **Sans Microsoft Clarity** : le site n'utilise plus cet outil d'analyse des visites, qui déposait des cookies tiers.
- **Code public du tirage** : les guides, l'aide et la FAQ recommandent désormais l'aléa public de drand au lieu de la loterie.
- **Pages plus rapides :** l'en-tête s'affiche en moins d'une seconde, même sur un réseau lent, et les pages ne sautent plus au chargement.
- **Application installée :** elle s'ouvre directement sur le générateur, dans la langue choisie, et fonctionne hors ligne dès la première visite.
- **Menu « Créer » visible sur les portables :** dans l'en-tête, la langue devient un globe avec son code.
- **Calculateur :** les résultats sont mis en évidence, les valeurs comme « 1 500 » ou « 2 € » sont comprises, et une saisie incomprise est signalée.
- **Affiche :** en A3 et A2, même composition qu'en A4, avec de grandes lettres, et un titre long passe sur deux lignes.
- **Alerte avant d'utiliser l'exemple :** la galerie et l'affiche demandent confirmation avant d'utiliser les textes d'exemple quand rien n'a été saisi.
- **API publique :** le quota du jour est rendu quand un lot échoue, et la documentation permet de charger les fichiers et explique les erreurs.
- **Guides des écoles et des associations :** ils indiquent la limite de 30 000 numéros, et celui des écoles commence par un résumé des étapes.
- **Un tirage plus facile à comprendre :** la « graine » s'appelle désormais « code public du tirage », et l'obtenir auprès de drand est la première étape.
- **Confirmation avant d'effacer :** « Recommencer » et « Tout effacer » demandent confirmation quand il y a du travail à perdre.
- **Téléchargements :** les boutons montrent que le fichier est en préparation et ne le téléchargent pas en double.
- **Partage :** le bouton de l'en-tête envoie la page où vous êtes, et les liens s'ouvrent dans votre langue.
- **Guides reliés aux outils :** les étapes mènent au tirage, à l'éditeur, à la calculatrice et aux autres pages.
- **Autorisation au Portugal :** la FAQ indique qu'elle se demande à la mairie (câmara municipal), avec un lien vers le texte officiel.
- **Erreurs à côté du champ :** dans « Créer », l'explication apparaît sous ce qu'il faut corriger, et « Générer les PDF » sans nom mène directement au champ.
- **Résultat bien visible :** la progression et les fichiers prêts apparaissent juste sous « Générer les PDF », et l'écran vous y conduit.
- **Imprimer à la bonne taille :** au téléchargement, nous vous rappelons de choisir « Taille réelle » ou 100 %.
- **Fiche de commande pour l'imprimeur :** elle précise que la numérotation figure déjà dans le PDF et prévoit une place pour la perforation et les carnets.
- **Politique de confidentialité :** elle dit combien de temps chaque chose est conservée, ce qui reste dans les sauvegardes et quand le tirage se connecte à un service externe.
- **Pannes dans votre navigateur :** le site apprend qu'une page a échoué par trois codes seulement, sans rien qui vous identifie.
- **Le tirage expliqué :** la page dit comment tirer au sort, pourquoi le résultat peut être vérifié et comment écarter les billets non vendus.
- **Outils reliés :** depuis la liste de prix, l'affiche, le calendrier et la calculatrice on accède au générateur, et la calculatrice y reporte la quantité de billets.
- **Barre du navigateur :** sur téléphone, elle prend la couleur du thème choisi.
- **« Modelo » au lieu de « template » :** dans la version portugaise, le fichier Canva porte désormais le même nom sur toutes les pages.
- **Messages d'erreur :** ils disent quoi faire ensuite, avec les noms des boutons de Canva dans votre langue.
- **Page d'accueil, « À propos » et questions fréquentes :** toutes indiquent 23 langues et expliquent mieux ce que devient votre modèle.
- **Feuille de suivi des ventes :** le nom de la tombola et les en-têtes sont lisibles en russe, grec, polonais, tchèque, chinois, japonais et coréen.
- **Calculateur :** au-delà de la limite de numéros par demande, il indique en combien de demandes diviser et prépare la première.
- **Résultats de recherche :** les descriptions des pages sont plus complètes dans plusieurs langues.
- **Logo et QR au bon endroit :** avec la position « Automatique », ils se placent dans un espace libre du billet. Si un numéro est couvert, l’aperçu vous en avertit.
- **Prix tels qu’on les écrit :** le prix du billet et la calculatrice reconnaissent davantage de devises, comme « kr. 5 » ou « 50.000đ ». Un prix mal écrit est refusé au lieu d’être deviné.
- **Bons par taille :** sur une liste de prix à deux tailles, un bon à jetons est produit pour chacune, avec son prix.
- **Tirage et autorisation :** le guide et la FAQ expliquent drand et rappellent qu’au Portugal, la méthode doit être convenue avec la mairie avant la vente.
- **Carte du gagnant :** accepte l’identifiant de la tombola, et les légendes se lisent bien dans toutes les langues.
- **Tableau du propriétaire :** les objectifs en cours de saisie ne se perdent plus, et une courte panne de base de données ne laisse plus de trous dans les statistiques.
- **Créer une tombola, plus simple :** l’essentiel est visible ; le reste est dans « Plus d’options » et « Listes et partage », qui s’ouvrent seuls au besoin. Chaque étape terminée est cochée, on indique ce qui manque pour générer et, après le téléchargement, la feuille de suivi et le tirage sont proposés.
- **Moins d’encombrement en haut :** les commentaires et le signalement de problèmes passent dans le menu, et le pied de page renvoie aux licences.
- La page d’accueil présente en quatre cartes ce que l’on peut faire, les avantages à part et une description de chaque outil.
- Les titres et descriptions des moteurs de recherche mettent d’abord le générateur de tombola, et moins Canva.

### Corrigé
- **Tickets de la galerie dans la langue choisie** : « N° », « Nom : », « Tél. : » et le texte d'exemple sortaient toujours en portugais. Les lettres « Đ », « Ď » et « ď » ne s'impriment plus sous forme de carré. Les miniatures du sélecteur de modèles suivent aussi la langue.
- **Un site plus sûr** : nouvelles limites pour les fichiers et images énormes, les PDF défectueux et les demandes trop nombreuses. Les adresses IP n'apparaissent plus dans les journaux du serveur, et la page du QR prévient qu'un billet copié affiche le même code.
- **Deux tombolas à la fois :** chaque onglet a son propre travail et les modèles ne se mélangent plus.
- **Recharger la page :** le préfixe, les numéros à sauter, le nom et toutes les autres options sont conservés.
- **Réseau coupé en cours de route :** la génération prévient et reprend seule, et une panne ne laisse plus le site vide ni n'efface ce qui était saisi.
- **Messages hors ligne :** les outils disent ce qui a échoué, et les aperçus reviennent avec la connexion.
- **Avis de session expirée :** il n'apparaît qu'aux personnes ayant perdu des fichiers, jamais sur les pages qui ne génèrent rien.
- **Tickets de la galerie :** un titre long ne passe plus sous le numéro, et tous les lots ont les mêmes caractères, lisibles même à 10.
- **Affiche plus lisible :** le nom de l'association et les lignes libres se lisent bien sur tous les modèles, et sans titre il est indiqué ce qui manque.
- **Calendrier des activités :** chaque jour occupe une ligne alignée, et les choix prennent la couleur du thème.
- **Grands caractères et téléphone :** toucher un champ sur iPhone n'agrandit plus la page, et avec un texte doublé il n'y a plus à faire défiler sur les côtés.
- **Navigation au clavier :** le contour se voit bien dans l'en-tête avec tous les thèmes, et l'en-tête ne passe plus sur deux lignes.
- **Sauvegarde :** elle inclut les codes de « Mes sauvegardes » et les modèles partagés par lien.
- **Lien du tirage :** il mène toujours au résultat affiché à l'écran, même si l'on modifie ensuite les champs.
- **Fichiers de la session :** ils ne disparaissent plus au bout de 30 minutes tant que la page est utilisée.
- **Changer de modèle quand le serveur est occupé :** soit tout change, soit rien ne bouge ; les deux ne se mélangent plus.
- **« Mes sauvegardes » :** enregistre toujours ce qui est à l'écran et rétablit toutes les options, y compris le QR code, la signature et les traits de coupe.
- **Liste de prix :** un avertissement apparaît près du champ quand un prix n'est pas valable, et changer d'occasion n'efface plus les articles ayant un prix ou une photo.
- **Liste de prix ou visuel partagé :** ouvrir le lien n'efface plus ce que vous prépariez ; vous pouvez revenir au vôtre.
- **Carte du gagnant :** les lots et les numéros longs ne sont plus coupés.
- **Lecteurs d'écran et clavier :** les numéros tirés sont annoncés, et la photo d'un article de la liste de prix s'ajoute sans souris.
- **Éditeur dans les autres langues :** le modèle de départ s'affiche dans la langue du site.
- **Exemple résolu :** le guide précise que le cas est inventé, et les comptes sont justes.
- **Pages d'aide :** le journal des modifications replie les anciennes versions, « Contact » indique toujours un moyen qui fonctionne, et « Page introuvable » renvoie à l'accueil et aux guides.
- **Numéro au milieu d'autres mots :** si le numéro d'exemple se trouve dans la même zone de texte que d'autres mots, ceux-ci restent à leur place et le numéro ne s'imprime plus par-dessus.
- **Chiffres avec un dessin prêt :** avec la galerie, ils ne sont plus affichés comme obligatoires.
- **Textes avec « 0001 » :** la galerie explique quoi changer quand un texte se confond avec le numéro du billet.
- **Fiche de commande pour l'imprimeur :** elle ne dit plus « en noir uniquement » quand les billets sont en couleur, et elle est lisible en russe, en grec, en chinois, en japonais et en coréen.
- **Sauvegardes :** au passage d'une année à l'autre, elles sont elles aussi remplacées au bout de 8 semaines.
- **Tutoriel :** tous les sujets restent sur la page, la recherche du navigateur les trouve donc.
- **Vidéos :** celles qui apparaissaient blanches avant la lecture ont maintenant une image de couverture.
- **Singulier et pluriel :** avec un seul billet, on lit « 1 numéro » et « 1 page », et la taille des fichiers utilise la virgule ou le point de votre langue.
- **Argent dans le calculateur :** au Portugal on écrit « 1500,00 € », et le bénéfice affiche le pourcentage pris en compte dans les calculs.
- **Calendrier des activités :** il commence à la date du jour là où vous êtes, et « Ajouter un jour » ne répète plus les jours.
- **Titre de l'affiche :** il reste lisible quelles que soient les couleurs choisies.
- **Liens et codes :** quand il n'est pas possible d'enregistrer ou d'ouvrir, le message le dit clairement, et un lien qui n'est pas celui d'un dessin ne provoque plus d'erreur inattendue dans l'éditeur.
- **Sans JavaScript :** l'avis s'affiche dans la langue de la page, et les liens vers les Conditions, la Confidentialité et le journal des modifications y sont aussi.
- **Politique de confidentialité :** elle précise que le nom donné à une sauvegarde reste aussi sur le serveur quand vous demandez un code.
- **Autorisation au Brésil :** en portugais du Brésil, les guides, la FAQ et l’avis du générateur renvoient au Ministério da Fazenda, et non à la mairie.
- **Session expirée :** la page en avertit et retire le téléchargement qui ne fonctionnait plus.
- **Aperçu :** le titre affiche les numéros présents sur la feuille, même avec des sauts et des séries, et lorsque le serveur est occupé, il réessaie tout seul.
- **Beaucoup de billets par feuille :** au-delà de 24, « Générer les PDF » demande toujours confirmation.
- **Modèles pivotés ou recadrés :** les numéros sortent droits, ou la page indique pourquoi le PDF ne convient pas.
- **Séries similaires :** « a- » et « A- » n’effacent plus les fichiers l’un de l’autre, et un préfixe avec barre oblique fonctionne désormais.
- **Nom de la tombola dans le QR :** les lettres accentuées sont conservées, sans l’accent, au lieu de disparaître.
- **Valeurs invalides :** certaines provoquaient une erreur inattendue ; le message indique désormais quoi corriger.
- **Éditeur de tombolas :** le contour suit les textes pivotés, et « Dupliquer » respecte la limite d’images.
- **Affiche d’exemple :** respecte le format, les couleurs, le logo et le fond que vous avez choisis.
- **Liste de prix sans pertes :** ce que vous écrivez pendant la préparation d’une photo est conservé, et le titre et les combinés suivent la langue.
- **Tirage à plusieurs lots :** le code de drand va au bon lot, et un champ vide ne compte plus comme zéro.
- **Un seul billet :** on lit « 1 billet » dans le montant à collecter, et les avertissements ne contiennent plus de mots avec « (s) ».
- **Application Windows (prochaine version) :** changer de thème ou de langue ne ferme plus la liste de prix, l’affiche, le calendrier ni l’éditeur, et quitter avec des modifications non enregistrées demande d’abord confirmation. Les fichiers enregistrés se rouvrent à l’identique.
- **Politique de confidentialité :** indique ce qui se passe lorsque vous regardez une vidéo YouTube sur le blog.
- **Séries sur les modèles prêts à l’emploi :** le préfixe (« A- ») tient dans le cadre du numéro et sur le talon, sans recouvrir le « N° ».
- **Avis de session :** « va bientôt expirer » n’apparaît plus pendant que vous écrivez dans le générateur.
- **Images de l’affiche et de l’éditeur :** le message d’une image refusée indique la bonne limite, et l’éditeur ne dépasse jamais 5 images.
- **Liste de prix dans l’application Windows (prochaine version) :** ouvrir un fichier ou choisir une autre occasion n’efface plus votre travail sans demander.
- **Textes :** corrigés le portugais du Brésil, les étiquettes de retrait en russe, polonais et ukrainien, et ce que dit le tutoriel sur le fond perdu.
- **Accessibilité et apparence :** meilleur contraste dans certains thèmes, options plus faciles à toucher sur téléphone, meilleure prise en charge du lecteur d’écran et du clavier, et la page ne défile plus de côté avec de longs noms dans les commentaires ni dans Safari.
- **Générateur et QR :** les messages d’erreur indiquent la bonne limite, un avertissement signale quand le nom de la tombola perd des lettres sur la page du QR, un code modifié ne paraît plus confirmé, la galerie dit combien de PDF sortiront et l’aperçu se refait quand on recharge un modèle.
- **Fichiers téléchargés :** le nom est dans la langue du site.
- **Liste de prix, calendrier et éditeur :** avec deux tailles plus rien ne se chevauche, les heures et les libellés se lisent mieux, les pages s’ouvrent sans erreur en hindi, une nouvelle activité commence un jour qui compte, chaque onglet garde sa liste, l’ancien lien disparaît après un changement et on peut saisir la largeur, la hauteur et la taille du texte dans l’éditeur.
- **Textes :** noms de boutons corrigés en ukrainien, allemand et suédois, portugais du Brésil sans restes du Portugal, messages en chinois sans « loterie », « 1 article » au singulier et guides avec des préfixes acceptés par le générateur.
- Application Windows : dans l’éditeur, une mesure impossible est corrigée aussitôt au lieu de figer le dessin ; dans le calendrier, une nouvelle activité commence au premier jour qui compte et le libellé « Ne compte pas » se lit en entier.
- En néerlandais, italien, roumain et catalan, le texte s’adresse désormais au lecteur de la même façon partout : interface, tutoriels et pages d’aide.

## 3.104.0 — 2026-12-04

### Nouveautés
- **Glossaire des erreurs dans le panneau d’administration** (onglet « Erros ») : chaque signature du journal des erreurs reçoit désormais une explication en langage simple de ce qu’elle signifie généralement et si le responsable peut l’ignorer ou doit vérifier le code, à côté du type, de la route, de la classe et de l’endroit déjà affichés. Aucune donnée nouvelle : cela interprète seulement ce que le panneau avait déjà.

## 3.103.0 — 2026-12-03

### Amélioré
- **Plus de pays et de robots nommés dans les statistiques :** le rapport quotidien et le panneau d'administration affichent désormais le nom de n'importe quel pays (avant, seuls une vingtaine en avaient un) et, pour les visites de robots, le nom des robots connus (Googlebot, Bingbot, Facebook, AhrefsBot, SemrushBot, PetalBot, Applebot, DuckDuckBot ou « Autre robot »). Le User-Agent brut n'est jamais conservé : seul ce nom d'une liste fermée arrive dans les statistiques.

## 3.102.0 — 2026-12-03

### Nouveautés
- **Nouvelle page « Questions fréquentes »** (`/perguntas-frequentes`, dans le menu « Aide ») : 12 vraies questions-réponses sur le service — gratuit ou pas, comptes, ce qui arrive aux fichiers envoyés, limites de numéros et de taille, ce que prouve le QR code du billet, la vérifiabilité du tirage, le mobile et l'installation en application, les langues, l'application Windows et la licence de la tombola. Dans les 23 langues, avec des données structurées `FAQPage`.

## 3.101.0 — 2026-12-03

### Nouveautés
- **Calculateur de rentabilité de la tombola** (`/calculadora-de-rifa`) : un outil de planification, uniquement dans le navigateur, pour calculer le bénéfice avant de fixer le prix du billet — indiquez le coût des lots, les autres frais, le prix du billet et le nombre espéré de ventes, et voyez les recettes, le bénéfice et le nombre de billets à vendre juste pour couvrir les frais.

## 3.100.0 — 2026-12-03

### Nouveautés
- **Nouveau glossaire des termes de la tombola** (`/glossario-de-rifas`) : une page de référence qui explique simplement les termes du site et du générateur — série et préfixe, talon, fond perdu, feuille de suivi, tirage vérifiable et sa graine, galerie de modèles, modèle, repères de coupe, QR code de vérification, numéro à ignorer, feuille et billet, lot de l'API, liste de prix, bon à jetons, le fichier des chiffres, étiquettes de retrait et l'éditeur de modèles. Lié depuis le menu « Aide » et l'index « Comment faire ».

## 3.98.0 — 2026-11-28

### Amélioré
- **Guide « Organiser une tombola pour l'association » réécrit** : il ne cite plus d'autres publics (clubs, pompiers) dans sa propre introduction ; il parle maintenant du bureau qui rend compte à l'assemblée générale, des statuts, des cotisations des adhérents et du trésorier qui vérifie les comptes avant l'assemblée.

## 3.97.0 — 2026-11-27

### Amélioré
- **Guides « Organiser une tombola pour l'école » et « … pour les pompiers » réécrits** : ils ne partagent plus la structure ni les phrases des autres guides par public. Celui de l'école parle désormais de qui décide (l'association de parents d'élèves ou le conseil d'école), du calendrier scolaire (réunion de parents, fin de trimestre), et insiste, dans le texte même et pas seulement dans un conseil, pour ne jamais écrire le nom d'un élève ni d'autres données personnelles sur le billet. Celui des pompiers parle du bureau ou du commandement de la caserne, d'un motif concret (un véhicule, des tuyaux, des équipements de protection), de la vente de porte à porte en uniforme et du QR de vérification pour garder la confiance de ceux qui achètent chaque année.

## 3.96.0 — 2026-11-27

### Amélioré
- **Les guides du club et de la fête de quartier ont maintenant un contenu propre** : `/rifas-para-clubes` et `/rifas-para-festas` ne reprennent plus presque le même texte que les autres guides par public ; ils parlent désormais de la réalité de chacun — le bureau et les couleurs du club, les sponsors ; le comité de riverains (ou juste un groupe de voisins, sans association formelle) et qui est responsable de l'argent jusqu'au tirage.

## 3.95.0 — 2026-11-27

### Corrigé
- **Titre de la page d'accueil après le chargement** : il ne montrait que « Gerador de Rifas » au lieu du titre complet déjà envoyé par le serveur à qui n'exécute pas JavaScript ; React rétablit maintenant le bon titre.
- **Décalage visuel dans l'en-tête** : mesurer ce qui tient à côté du nom de l'appli pouvait, un instant, faire passer l'en-tête sur deux lignes et repousser le reste de la page vers le bas ; la vraie cause a été trouvée (pas les publicités) et corrigée.

### Amélioré
- **La page d'accueil garde son explication et ses guides après le montage** : « Comment ça marche », le tutoriel, la vidéo, « À propos » et les guides « Comment faire » vivent désormais aussi dans le corps de la page, pas seulement dans le menu « Aide ».
- **Les langues se chargent en parallèle** : demander les textes de l'interface n'attend plus la liste des langues juste pour décider la langue de la page, ce qui accélère le premier affichage avec contenu sur mobile et connexion lente.
- **Guide « Organiser une tombola pour la paroisse » avec plus de voix propre** : décider avec le conseil paroissial, le tirage vérifiable comme réponse à la confiance des acheteurs, et plus de mention d'une autorité locale précise (elle varie selon la région).

## 3.94.0 — 2026-11-26

### Corrigé
- **Petit texte dans la galerie de modèles, sur mobile** : dans le panneau « Pas de modèle ? Choisissez-en un dans la galerie », la liste « Combien de lots », le format de la date et le champ « texte avant la date » s'affichaient à 14 px, comme les trois champs déjà corrigés dans la version précédente. Ils affichent désormais au moins 16 px.
- **L'étape 2 n'indique « (obligatoire) » que lorsque c'est vraiment le cas** : en choisissant un modèle de la galerie (qui fournit déjà les chiffres), le titre de l'étape 2 n'affiche plus « (obligatoire) » tant que le champ est rempli.

### Amélioré
- **La description de la page d'accueil n'exige plus Canva** : la description affichée dans les moteurs de recherche ne parlait que du modèle Canva ; elle indique maintenant aussi qu'on peut choisir un modèle déjà prêt dans la galerie, sans en avoir besoin.

## 3.93.0 — 2026-11-26

### Corrigé
- **Petit texte dans trois champs sur mobile** : les champs du maximum par fichier, de la couleur des numéros et du nom des fichiers affichaient un texte de moins de 16 px, ce qui fait zoomer automatiquement iOS Safari au focus. Ils ont désormais la même taille que les champs voisins.

### Amélioré
- **« À propos » dit qui fait le Générateur de Tombolas** : lorsque le responsable du service s'identifie (le même réglage que pour les Conditions et la Confidentialité), la page « À propos » indique désormais qui l'a créé et le maintient, et que l'application Windows est arrivée en premier.

## 3.92.0 — 2026-11-26

### Corrigé
- **Texte de l'étape 4 (« Destination ») sur le site** : le tutoriel et la page d'accueil disaient « choisissez le dossier où enregistrer les PDF », vrai seulement dans l'application Windows — sur le site, les fichiers se téléchargent automatiquement via le navigateur. Le texte du site ne parle plus d'aucun dossier.

## 3.91.0 — 2026-11-26

### Amélioré
- **La galerie de modèles a désormais le même poids visuel que l'envoi du modèle** : sur la page d'accueil, choisir un modèle déjà fait (sans Canva) n'est plus un lien secondaire caché sous l'envoi du PDF — il a maintenant un encadré avec la même importance.
- **Plus de liens entre les pages** : les guides du tirage et du tarif renvoient désormais vers leur propre outil (`/sorteio`, `/precario`) au lieu du générateur de tombolas, et la page d'accueil renvoie aussi désormais vers l'index des guides « Comment faire » (`/como-fazer`).

## 3.90.0 — 2026-11-26

### Corrigé
- **La page en portugais ne change plus de langue toute seule**: visiter une adresse sans préfixe (`/`, `/tutorial`, …) sans que le navigateur indique le portugais — le cas de nombreux robots de recherche et de certains navigateurs — faisait réécrire l'URL et tout le contenu en anglais. Sans préfixe veut désormais toujours dire portugais, comme prévu; les 21 langues avec préfixe continuent de fonctionner pareil. Le `robots.txt` arrête aussi de bloquer entièrement `/api/linguas`, `/api/textos`, `/api/guia(s)` et la documentation de l'API publique (`/api/v1/docs`), pour que les moteurs de recherche puissent bien afficher et indexer le site.

### Amélioré
- **Sélecteur de langue plus rapide**: les noms natifs des langues dans le sélecteur (comme « Tiếng Việt » ou « Čeština ») utilisent désormais la police du système au lieu de celle de la marque, la page n'a donc plus besoin de télécharger des glyphes en plus juste pour les afficher — ce qui retardait le texte principal et le déplaçait parfois.

## 3.89.0 — 2026-11-26

### Amélioré
- **Trois bibliothèques d'images de contour de plus dans le tarif : Tabler Icons, Lucide et Material Symbols** (sans exiger de crédit) : plus de 100 articles ont gagné des alternatives de ces bibliothèques, choisies une à une pour bien représenter l'article (contrairement aux précédentes, il n'y a pas de moyen automatique de les trouver). Contrairement aux images en couleur, celles-ci se peignent de la couleur du texte du moment — du site, de l'appli Windows ou du papier choisi dans le PDF — pour ne jamais devenir invisibles sur un thème sombre ou un papier sombre.

## 3.88.0 — 2026-11-21

### Amélioré
- **Deux bibliothèques d'images de plus dans le tarif : Twemoji et OpenMoji** : elles rejoignent Noto Emoji et Fluent Emoji 3D, sans remplacer aucune image déjà présente — le sélecteur regroupe désormais les images par bibliothèque, avec le nom de chacune. Twemoji (CC BY 4.0) et OpenMoji (CC BY-SA 4.0) exigent un crédit aux auteurs, qui apparaît dans la Politique de confidentialité et, seulement quand une de ces images est vraiment utilisée, dans le pied de page du PDF et des étiquettes de retrait générés.

## 3.87.0 — 2026-11-21

### Amélioré
- **Plus d'images au choix dans le tarif, grâce au Fluent Emoji 3D de Microsoft (licence MIT, sans obligation de crédit)** : les 93 articles du catalogue ont gagné, en plus des images Noto Emoji habituelles, une alternative en style 3D là où elle existe pour ce code — aucune des images existantes n'a été remplacée.

## 3.86.0 — 2026-11-21

### Amélioré
- **Espace entre les tickets et traits de coupe entre chacun**: en activant les traits de coupe, le jeu qui n'agrandissait avant que la marge devient de l'espace entre les tickets, et les traits (avant seulement dans les marges de la feuille) apparaissent désormais aussi entre chaque ticket.

## 3.85.0 — 2026-11-21

### Corrigé
- **Vraie page 404** : un lien erroné affichait le générateur caché sous le statut 404. Une vraie page « Page introuvable » traduite apparaît désormais, avec un lien de retour.
- **Icône de secours (favicon.ico)** : pour les anciens outils qui ne vérifient que ce chemin.

## 3.84.0 — 2026-11-21

### Nouveautés
- **Dessin « Anniversaire » dans la galerie et la liste de prix** : ballons, fanions et confettis en rose, turquoise et jaune — le 25e dessin qui vient s'ajouter aux précédents, pour que la fête d'anniversaire ait son propre style sur les tickets, la liste de prix et les jetons.

## 3.83.0 — 2026-11-21

### Amélioré
- **Plus d'images au choix par article de la liste de prix** : chaque article du catalogue peut désormais avoir jusqu'à 8 images (au lieu de 5) — les 93 ont gagné au moins une nouvelle alternative, choisie en rapport (l'eau a gagné une vague, le café un maté, le gâteau des confettis…).

## 3.82.0 — 2026-11-20

### Corrigé
- **Marges inégales en remplissant la feuille avec moins de tickets que la capacité maximale** : demander moins de tickets par feuille que le maximum les laissait collés en haut à gauche, avec tout le jeu en bas à droite — la guillotine droite ne les séparait plus bien. Ils sont maintenant toujours centrés, avec la même marge sur les quatre côtés.

## 3.81.0 — 2026-11-20

### Nouveautés
- **Étiquettes de retrait** : on paie à un endroit et on retire ailleurs ? Sur la page de la liste de prix, chaque article devient une étiquette avec l'image, le nom, le prix (si vous voulez) et la zone de retrait (le bar, la cuisine…), avec les exemplaires de votre choix, 24 par feuille A4 avec guides de découpe et une couleur par zone. Une formule donne une étiquette par article, chacune dans la zone de sa rubrique (site et appli Windows ; tutoriel et vidéos inclus).

## 3.80.0 — 2026-11-20

### Nouveautés
- **Formules entre rubriques dans la liste de prix** : réunissez 2 à 4 articles du catalogue, même de rubriques différentes (par exemple un sandwich et une boisson), à un seul prix. La formule apparaît dans une nouvelle rubrique, «Formules et menus», avec les images des articles côte à côte, et peut avoir son propre nom (site et appli Windows).

## 3.79.0 — 2026-11-20

### Nouveautés
- **Couleurs et logo dans la liste de prix** : vous pouvez changer la couleur principale, la couleur d'accent et celle du papier du modèle (les prix s'adaptent seuls pour rester lisibles) et placer le logo de votre association (PNG ou JPG) dans l'en-tête, à gauche ou à droite, ou dans le pied de page (site et appli Windows). Les couleurs et l'emplacement restent dans le fichier de la liste et dans le lien partagé ; le logo ne sert qu'à dessiner l'aperçu et le PDF et n'est jamais conservé.

## 3.78.0 — 2026-11-20

### Nouveautés
- **Jusqu'à 5 images au choix par article** : dans la liste de prix, cliquez sur l'image d'un article du catalogue et choisissez celle que vous préférez parmi 5 au maximum (l'eau peut être une goutte, un robinet, des glaçons, un verre…). Le choix apparaît dans le PDF et reste dans le fichier de la liste et dans le lien partagé (site et appli Windows).

## 3.77.0 — 2026-11-20

### Amélioré
- **Listes et lignes de la liste de prix mieux rangées** : toutes les listes déroulantes du site ressemblent désormais aux autres champs, avec une flèche qui suit le thème (clair et sombre). Dans la liste de prix, le × qui retire un article et le bouton photo prennent bien moins de place, les prix ne passent plus à la ligne et, sur téléphone, le nom est en haut et les champs en dessous.

## 3.76.0 — 2026-11-20

### Nouveautés
- **Vos propres photos dans la liste de prix** : sur chaque article, cliquez sur «Photo» pour mettre votre image (PNG ou JPG) à la place de l'icône (jusqu'à 20 par liste ; site et appli Windows). La photo est réduite sur votre ordinateur et ne sert qu'à dessiner l'aperçu et le PDF : elle n'est conservée ni sur le serveur, ni dans le fichier de la liste, ni dans le lien partagé.

## 3.75.0 — 2026-11-20

### Nouveautés
- **Partager la liste de prix par lien** (sur le site, quand le service a une base de données) : «Partager par lien» sur la page de la liste crée un lien que chacun peut ouvrir pour voir et poursuivre votre liste (textes, articles, prix et modèle). Elle est conservée 90 jours après le dernier accès, sans rien sur qui la partage ; la Politique de confidentialité a été mise à jour.

## 3.74.0 — 2026-11-20

### Nouveautés
- **Deux tailles dans la liste de prix** : activez «Deux tailles (deux prix par article)» (site et appli Windows) pour saisir deux prix par article (par exemple petit et grand, ou l'article et le menu). Les deux colonnes sortent alignées, avec les noms de votre choix au-dessus («Petit» et «Grand» par défaut), et sont enregistrées dans le fichier de la liste.

## 3.73.0 — 2026-11-20

### Nouveautés
- **Cartes de table** : dans le format de la liste de prix, choisissez «Cartes de table (4 par feuille A4)» (site et appli Windows) et la liste sort en cartes A6, quatre sur une feuille A4 avec des repères de découpe en pointillés, prêtes à imprimer et à découper pour les tables (jusqu'à 12 articles).

## 3.72.0 — 2026-11-20

### Nouveautés
- **Liste de prix «tableau noir»** : un nouveau modèle dans la liste «Occasion et thème» (et dans l'appli Windows) : fond vert foncé de tableau d'école, cadre en bois et texte à la craie (blanc et jaune), idéal pour la buvette, la terrasse ou la salle de classe.

## 3.71.0 — 2026-11-20

### Nouveautés
- **Bons de jetons numérotés** (dans la liste de prix, avec une monnaie inventée ; et «Extras → Liste de prix… → Bons numérotés…» dans l'appli Windows) : choisissez combien de jetons vaut chaque bon, le titre et une note, voyez le bon au modèle de la liste et créez-les. On continue dans le générateur de tombolas, qui numérote les bons avec séries, QR de vérification et feuilles prêtes à imprimer.

## 3.70.0 — 2026-11-20

### Nouveautés
- **Générateur de listes de prix pour fêtes** (`/precario`, et «Extras → Liste de prix…» dans l'appli Windows) : choisissez l'occasion (celle de la période est suggérée) et les articles d'un catalogue illustré, saisissez les prix dans la monnaie de votre pays ou dans une monnaie inventée (jetons…) et téléchargez le PDF (ou une image) prêt à imprimer, en A5, A4 ou A3 et avec les 24 modèles de la galerie. Il y a aussi un nouveau guide : «Comment faire la liste de prix d'une fête».

## 3.69.0 — 2026-11-19

### Nouveautés
- **Portugais du Brésil** (`/pt-br`) : le site, les guides et les pages légales existent aussi en portugais du Brésil, avec son vocabulaire, une Politique de confidentialité adaptée à la LGPD brésilienne et la langue choisie toute seule quand le navigateur est en pt-BR. Le portugais du Portugal reste le même, sans préfixe dans l'adresse.

## 3.68.0 — 2026-11-19

### Nouveautés
- **Trois nouveaux guides, par thème** (et non par public) : comment numéroter les billets d'une tombola, comment faire un tirage vérifiable (il renvoie à la page «Tirage») et combien de billets faire et à quel prix. Ils sont dans «Tous les guides» (`/como-fazer`), en 22 langues.

## 3.67.0 — 2026-11-19

### Nouveautés
- **Index des guides «Comment faire»** (`/como-fazer`) : une page qui liste tous les guides avec un résumé, et chaque guide se termine par des liens vers les autres. Aussi dans le menu «Aide» («Tous les guides»).
- Les guides et l'index indiquent à Google leur chemin (Accueil › Comment faire › guide) pour l'afficher dans les résultats.

## 3.66.0 — 2026-11-19

### Nouveautés
- **Invitation à laisser un commentaire :** après le téléchargement de vos tombolas, un avis discret apparaît (une seule fois par appareil) pour vous inviter à laisser un commentaire, anonyme si vous le souhaitez. Vous pouvez le fermer avec « Pas maintenant ».

## 3.65.0 — 2026-11-19

### Amélioré
- **Un site plus léger et plus sûr :** si vous ne faites que générer des tombolas, vous téléchargez 24 % de code en moins (le panneau d'administration, l'éditeur de modèles et le tirage ne se chargent qu'à l'ouverture de la page). Le site envoie aussi désormais des en-têtes de sécurité et répond aux vérificateurs de liens et aux aperçus de partage.

## 3.64.0 — 2026-11-19

### Nouveautés
- **Sauvegarde hebdomadaire des données du panneau d'administration :** chaque lundi le service enregistre, dans le stockage du même fournisseur que la base de données, une copie de l'historique, des objectifs, du journal des actions, des commentaires et des textes SEO (8 dernières semaines), avec un script pour la restaurer.

## 3.63.0 — 2026-11-19

### Nouveautés
- **Performances réelles du site dans les statistiques :** le panneau d'administration montre, par jour, le temps d'affichage de la page, le mouvement du contenu et le temps de réponse à un clic, mesurés dans les navigateurs des visiteurs (mobile et ordinateur). Seulement trois nombres anonymes par visite ; la Politique de confidentialité a été mise à jour.

## 3.62.0 — 2026-11-19

### Nouveautés
- **Origine des visites dans les statistiques :** le panneau d'administration montre désormais d'où viennent les visites, en catégories générales (recherche, réseaux sociaux, e-mail, autres sites ou directes) et par campagne (utm_source), pour mesurer une diffusion. L'adresse de la page d'origine et l'IP ne sont jamais conservées ; la Politique de confidentialité a été mise à jour.

## 3.61.0 — 2026-11-19

### Nouveautés
- **Journal des actions dans le panneau d'administration :** qui a fait quoi et quand dans le panneau est conservé 400 jours (connexions, commentaires supprimés ou masqués, clés d'API, textes SEO, objectifs), sans données de visiteurs ni mots de passe.

## 3.60.0 — 2026-11-19

### Nouveautés
- **Objectifs quotidiens dans le panneau d'administration :** le responsable fixe une cible par jour (sessions, générations, numéros générés, téléchargements…) et voit si le dernier jour l'a atteinte, la moyenne des 7 derniers jours et sur combien elle l'a été ; le rapport quotidien par e-mail contient la même section.

## 3.59.0 — 2026-11-19

### Nouveautés
- **Commentaires avec statut dans le panneau d'administration :** le responsable peut marquer chaque commentaire comme lu, favori ou masqué (un commentaire masqué disparaît de la page publique mais n'est pas perdu), filtrer par statut et voir combien restent à lire.

## 3.58.0 — 2026-11-19

### Nouveautés
- **Quotas de l'hébergement gratuit dans le panneau d'administration :** on voit combien des 750 heures mensuelles de Render le service a consommées (avec la projection jusqu'à la fin du mois) et l'espace occupé par la base de données sur le plan gratuit de Neon, avec un avertissement dans le rapport quotidien par e-mail avant épuisement.

## 3.57.0 — 2026-11-19

### Nouveautés
- **Repères de version sur les graphiques du panneau d'administration :** chaque graphique quotidien signale le jour où une nouvelle version de l'application est arrivée (et le rapport quotidien dit laquelle), pour relier une hausse d'erreurs ou de temps de réponse à la mise à jour qui l'a causée.

## 3.56.0 — 2026-11-19

### Nouveautés
- **Résumé hebdomadaire et mensuel par e-mail pour le responsable du site :** le lundi arrive le résumé de la semaine et le 1er celui du mois, avec les totaux comparés à la période précédente et une miniature de chaque jour. Ils lisent l'historique permanent. Uniquement des comptages.

## 3.55.0 — 2026-11-19

### Nouveautés
- **Alertes immédiates par e-mail pour le responsable du site :** en cas de série d'erreurs serveur, de redémarrages du moteur, de mémoire proche de la limite ou de base de données muette, un avertissement arrive aussitôt (sans attendre le rapport quotidien et sans se répéter pendant 6 heures). Uniquement des comptages.

## 3.54.0 — 2026-11-19

### Nouveautés
- **Historique permanent dans le panneau d'administration :** un résumé de chaque jour est enregistré après minuit, l'évolution quotidienne montre donc des mois et jusqu'à 2 ans (avant, seulement 90 jours). Uniquement des comptages, comme le reste du panneau.

## 3.53.0 — 2026-11-19

### Nouveautés
- **Rapport quotidien par e-mail pour le responsable du site :** chaque jour, juste après minuit, un e-mail arrive avec tout ce qui a été enregistré pendant la journée qui vient de se terminer (utilisation, public, erreurs et ressources du serveur), comparé à la moyenne des 7 jours précédents, pour suivre l'application sans ouvrir le panneau. Uniquement des comptages : jamais de données des visiteurs.

## 3.52.0 — 2026-11-19

### Amélioré
- **Commentaires sans adresse IP :** à la place de l'IP, seul le pays d'où le commentaire a été envoyé est conservé (seul le responsable du site le voit). L'adresse IP n'est plus conservée : celles des commentaires précédents ont été supprimées et la Politique de confidentialité a été mise à jour.

## 3.51.0 — 2026-11-19

### Nouveautés
- **Commentaires :** une page « Commentaires » où chacun voit ce que les autres pensent du générateur, et une page pour laisser le sien : vous pouvez rester anonyme ou afficher un nom (sans nom, « Visiteur n° … » apparaît). L'adresse IP n'est conservée que pour le responsable du site, pour limiter les abus, n'est jamais affichée et est supprimée au bout de 90 jours.
- **Signaler un problème :** nouvelle page où vous décrivez un bug et, en cliquant sur « Ouvrir », il est créé directement sur le GitHub du projet, sans compte (votre IP n'est pas envoyée et les informations techniques du navigateur ne partent que si vous les ajoutez).
- Les deux pages et les boutons « Commentaires » et « Signaler un problème » sont bien visibles dans l'en-tête, le menu et le pied de page ; la Politique de confidentialité (22 langues) explique ce qui est conservé.

## 3.50.0 — 2026-11-18

### Amélioré
- **Un en-tête qui s'adapte à l'écran :** toutes les options sont alignées à droite, sur une seule ligne et sans trous, et à mesure que l'écran rétrécit elles passent une à une dans un menu « hamburger » (d'abord le mode clair/sombre et le style, le don en dernier). Sur téléphone, il ne reste que le nom de l'application et le bouton du menu, qui s'ouvre avec les pages, l'aide, le partage et les réglages.

## 3.49.0 — 2026-11-18

### Nouveautés
- **Tableau de bord avec l'évolution jour par jour :** une nouvelle vue « Évolution quotidienne » montre, sur jusqu'à 90 jours, tout ce que le serveur enregistre en base (sessions, générations, numéros générés, langues, pays, styles, galerie, éditeur, API, requêtes, temps de réponse, CPU et mémoire…), avec la tendance de chaque indicateur et le téléchargement de l'ensemble en CSV. C'est une fonction du tableau de bord du propriétaire : les visiteurs ne voient aucune différence.

## 3.48.0 — 2026-11-18

### Amélioré
- **Menu « Aide » dans l'en-tête :** le tutoriel, la vidéo et les guides « Comment faire » sont regroupés dans un seul onglet, « Aide ». L'en-tête est plus court et le nom de l'application s'affiche toujours en entier sur une seule ligne, dans toutes les langues et tailles d'écran.

## 3.47.0 — 2026-11-15

### Amélioré
- **Galerie de modèles :** la liste des dessins n'est plus coupée ni mal placée dans certains thèmes ; chaque lot a son numéro ; chaque zone de texte affiche sa limite de caractères (par exemple 12/50) ; et le bouton « Utiliser ce modèle » n'est plus collé à la dernière zone.
- **Date du tirage dans un calendrier à part :** au lieu du champ du navigateur (qui affichait « jj/mm/aaaa » et un sélecteur dans une autre langue que celle du site), il y a un calendrier dans les 22 langues, avec les mois et les jours de la semaine dans la langue choisie, la date écrite comme cette langue l'écrit, le bon premier jour de la semaine et les boutons « Aujourd'hui » et « Effacer ». Il fonctionne au clavier (flèches, Page préc./suiv., Début/Fin, Entrée et Échap).
- **Un « À propos » plus complet :** le texte a été réécrit, dans les 22 langues, et explique à qui s'adresse le générateur, ce qu'il fait, quoi faire après l'impression, comment il protège la vie privée et où l'utiliser.

## 3.46.0 — 2026-11-15

### Amélioré
- **Don plus visible :** quand le service a un lien de don, le bouton apparaît maintenant dans l'en-tête (à côté de « Partager ») et, après la génération des fichiers, avec une courte invitation. Il reste aussi dans le pied de page.

## 3.45.0 — 2026-11-14

### Amélioré
- **Galerie de modèles sur une seule ligne :** les 24 dessins se choisissent maintenant dans une zone d'une ligne où chaque option montre une miniature du modèle, au lieu d'une longue liste de boutons. Elle fonctionne à la souris, au toucher et au clavier (flèches, Début/Fin, une lettre, Entrée et Échap).

## 3.44.0 — 2026-11-14

### Amélioré
- **Confidentialité :** les comptages d'utilisation incluent désormais le pays de la visite (seulement le code, déduit par le réseau de l'hébergeur ; l'adresse IP n'est toujours pas conservée). La Politique de confidentialité l'explique dans les 22 langues.

## 3.43.1 — 2026-11-14

### Amélioré
- **Pied de page plus propre :** les guides « Comment faire » n'apparaissent plus que dans le groupe de l'en-tête ; ils ne se répètent plus en bas de page.

## 3.43.0 — 2026-11-14

### Amélioré
- **Date du tirage dans un calendrier :** dans la galerie de modèles, vous choisissez la date dans un calendrier puis la façon dont elle apparaît sur le billet (31/12/2026, 31 déc. 2026, 31 décembre 2026 ou avec le jour de la semaine), écrite dans la langue du site. On peut toujours la saisir à la main, désormais jusqu'à 60 caractères.
- **Textes plus larges :** les pages de texte (guides, tutoriel, conditions…) occupent maintenant toute la largeur de la page, avec moins de lignes et de paragraphes.

## 3.42.0 — 2026-11-14

### Amélioré
- **En-tête :** le nouveau groupe « Comment faire », à côté du tutoriel, réunit les guides (écoles, associations, clubs, pompiers, fêtes de quartier et paroisses). Le bouton « Partager » est passé du pied de page à l'en-tête, mis en avant, et sa liste montre les icônes de WhatsApp, Telegram, Facebook, e-mail et « Copier le lien ».

## 3.41.0 — 2026-11-14

### Amélioré
- **Aperçu automatique :** quand vous changez le modèle, les chiffres, le logo ou tout champ qui modifie la page finale (numéros, chiffres, feuille, séries, couleurs, QR…), l'aperçu avec de vrais numéros se refait tout seul, sans cliquer sur « Aperçu ». En cas de problème, la raison s'affiche près de la visionneuse, sans fenêtre.

## 3.40.0 — 2026-11-14

### Nouveautés
- **De 3 à 10 lots dans la galerie :** dans les 24 dessins de la galerie, vous choisissez combien de lots porte le billet (3 à 10 ; avant, 3 au maximum). À partir de 6, ils passent sur deux colonnes. Aussi dans l'appli Windows.

## 3.39.0 — 2026-11-13

### Nouveautés
- **Appli Windows 2.7 :** la galerie et l'éditeur de modèles acceptent désormais le latin étendu, le vietnamien, le grec, le cyrillique, le chinois, le japonais et le coréen, comme le site depuis la 3.37 (l'hindi, l'arabe et l'hébreu manquent encore). À télécharger depuis la page du Changelog.

## 3.38.0 — 2026-11-13

### Nouveautés
- **Bouton « Partager » :** en bas de page et, après la génération des fichiers, sur la carte de livraison. Il ouvre une courte liste (partage du téléphone ou de l'ordinateur, WhatsApp, Telegram, Facebook, e-mail et « Copier le lien ») pour faire connaître le générateur à d'autres associations, écoles et comités des fêtes. Les liens ne portent que l'adresse du site dans la langue utilisée : aucun suivi, rien n'est conservé. Il a un sujet dans le tutoriel et une vidéo.

## 3.37.0 — 2026-11-13

### Nouveautés
- **Plus de lettres dans la galerie et l'éditeur de modèles :** les textes peuvent désormais utiliser le latin étendu (polonais, tchèque, roumain, turc…), le **vietnamien, le grec, le cyrillique (russe, ukrainien)**, le **chinois, le japonais et le coréen**. L'hindi, l'arabe et l'hébreu manquent encore (ils demandent une technologie d'écriture que le générateur de PDF n'a pas) et affichent un avertissement au lieu d'une image abîmée. Dans les PDF, seul le texte saisi change ; ce qui sortait déjà pareil reste pareil.

## 3.36.0 — 2026-11-13

### Nouveautés
- **Guide « Comment faire » pour les paroisses :** « Pour les paroisses » (lien en bas de page), avec la marche à suivre pour organiser une tombola paroissiale : fêtes patronales, kermesses, travaux, paniers de Noël et catéchisme. Il existe en 22 langues et rappelle de vérifier auprès de la mairie si la tombola exige une autorisation.

## 3.35.0 — 2026-11-13

### Nouveautés
- **Appli Windows 2.6 :** le menu « Extras » gagne « Enregistrer la demande… » et « Ouvrir une demande… » (un fichier .rifas avec les numéros, le nom, les séries, les couleurs et les traits de coupe, sans modèle ni chemins), l'éditeur de modèles peut ajouter des images (PNG ou JPG) et « Affichage → Visuel » passe de 2 aux 14 thèmes du site (les couleurs seulement). Elle apporte aussi ce qui est venu depuis la 2.4 : l'éditeur, les 24 modèles de la galerie et les 22 langues.

## 3.34.0 — 2026-11-13

### Nouveautés
- **Trois nouveaux guides « Comment faire » :** « Pour les clubs », « Pour les pompiers » et « Pour les fêtes de quartier » (liens en bas de page), avec la marche à suivre pour organiser une tombola dans chaque cas. Ils existent en 22 langues et rappellent de vérifier auprès de la mairie si la tombola exige une autorisation.

## 3.33.0 — 2026-11-13

### Nouveautés
- **API publique par lots** (`/api/v1`, avec Swagger sur `/api/v1/docs`) : elle permet à d'autres programmes de générer plusieurs demandes de tickets à partir d'un seul modèle, avec une clé, des quotas quotidiens et des limites. Les utilisateurs du site passent toujours en premier.
- **Quatre nouvelles langues :** catalan, ukrainien, indonésien et vietnamien. Le site et l'appli Windows passent à 22 langues, avec tutoriel, conditions, confidentialité, guides pratiques et captures.
- **Textes pour les moteurs de recherche modifiables par langue :** le propriétaire modifie dans le panneau d'administration les titres, descriptions et guides de chaque langue, stockés en base de données et sans nouveau déploiement.

## 3.32.0 — 2026-11-13

### Nouveautés
- **20 nouveaux modèles dans la galerie (24 au total) :** Páscoa, Carnaval, Santos Populares, Coração, Praia, Halloween, Magusto, Futebol, Escola, Festival, Solidária, Bombeiros, Retro, Minimalista, Vindima, Arraial, Tesouro, Primavera, Inverno, Cinema. Tous dessinés de zéro pour ce projet, avec talon, sur le site et dans l'appli Windows (où la galerie devient une liste déroulante).

## 3.31.0 — 2026-11-13

### Nouveautés
- **Éditeur de modèles v2 :** annuler et rétablir (Ctrl+Z, Ctrl+Y), dupliquer (Ctrl+D), changer l'ordre de superposition, ajouter le logo (PNG ou JPG) et **partager le dessin par lien** : il est conservé 90 jours après le dernier accès, sans images et sans données sur qui partage (il n'apparaît que si le service a une base de données). La politique de confidentialité le dit.
- **Appli Windows 2.5 :** reçoit l'éditeur de modèles (menu Extras) et passe à Python 3.15.

### Amélioré
- Le Changelog a un lien pour télécharger l'appli Windows.

## 3.30.0 — 2026-11-12

### Nouveautés
- **Pages « Comment faire » :** deux guides écrits, « Pour les écoles » et « Pour les associations » (liens en bas de page), avec la marche à suivre pour organiser une tombola : dessiner le billet, une série par classe ou vendeur, imprimer avec des repères de coupe, suivre les ventes et faire un tirage vérifiable. Ils sont dans les 18 langues et rappellent de vérifier auprès de la mairie si la tombola exige une autorisation.

## 3.29.0 — 2026-11-12

### Amélioré
- **Publicités sur les côtés :** quand les publicités sont activées (ce n'est pas le cas pour l'instant), sur les grands écrans elles apparaissent de part et d'autre du contenu, une de chaque côté, fixes et sans déplacer la page ; sur les autres écrans, il y a un seul bloc à la fin de la page. Elles n'apparaissent toujours pas dans l'éditeur, dans les fichiers générés ni dans l'appli Windows.

## 3.28.0 — 2026-11-12

### Nouveautés
- **Publicités Google (préparées, désactivées) :** le site peut afficher un bloc de publicités Google (AdSense) à la fin de la page d'accueil, du tutoriel, de « À propos », du tirage et du changelog. Elles n'apparaissent jamais dans l'éditeur, dans les fichiers générés, dans la vérification des billets, dans le tableau de bord ni dans l'appli Windows, et dans l'Espace économique européen et au Royaume-Uni seulement après votre choix dans le message de consentement de Google. La politique de confidentialité le dit, dans les 18 langues, quand les publicités sont activées ; pour l'instant elles sont désactivées jusqu'à ce que le propriétaire du service les configure.

## 3.27.0 — 2026-11-12

### Nouveautés
- **Éditeur de modèles :** au lieu d'un modèle Canva, dessinez le billet sur le site (page « Éditeur de modèles », liée depuis l'étape 1) : ajoutez des textes, des rectangles, des lignes et le numéro 0001 (une fois, ou deux avec un talon), faites glisser chaque élément à la souris ou avec les flèches, changez couleurs, tailles et fond, puis cliquez sur « Utiliser ce modèle ». L'écran utilise la police Vera, la même que le PDF : ce que vous voyez est ce que vous obtenez ; le brouillon reste dans le navigateur. Les textes ne peuvent pas contenir de suites comme 0123, que le programme confondrait avec le numéro du billet (l'écran et le serveur vous avertissent).

## 3.26.0 — 2026-11-12

### Nouveautés
- **Cinq nouveaux thèmes :** Halloween, Plage, Vieux journal, Terminal vert et Affiche de cirque, chacun en clair et en sombre. Le site compte désormais 14 thèmes ; la structure est la même partout (seuls les couleurs et l'aspect changent).

## 3.25.0 — 2026-11-08

### Nouveautés
- **Une adresse par langue pour les moteurs de recherche :** chaque langue a sa propre adresse (/en, /ja/tutorial…) avec titre, description et texte dans cette langue, et le site indique à Google quelles versions sont équivalentes (hreflang). Le portugais reste en /. La langue choisie apparaît désormais dans la barre d'adresse.

## 3.24.1 — 2026-11-08

### Amélioré
- **Cases à cocher alignées :** « Une couleur par série » et les autres cases se placent à côté de leur texte, et non plus à l'autre bout de la carte.

## 3.24.0 — 2026-11-08

### Amélioré
- **Tutoriel avec des captures du site :** les sujets de base du tutoriel montrent désormais le site lui-même, dans les 18 langues, au lieu de l'appli Windows.

## 3.23.0 — 2026-11-08

### Nouveautés
- **Tutoriel et vidéo pour chaque fonction :** le tutoriel a un sujet par fonction (séries, liste et feuille de suivi, traits de coupe, galerie, votre marque, QR, tirage, enregistrer et partager, installer comme application, thèmes), chacun avec une courte vidéo enregistrée dans l'interface elle-même, en portugais et en anglais.
- **Changelog, Conditions, Confidentialité et Contact en 18 langues :** le texte s'affiche dans la langue choisie. Le Changelog donne un résumé traduit de chaque version (la version complète est en portugais) ; les textes juridiques sont des traductions sans relecture native et, en cas de différence, la version portugaise prévaut.
- **Appli Windows 2.4** avec ce que le site a gagné depuis la 3.10 : menu « Extras » avec séries, préfixes et couleur par série, numéros ignorés, couleur des numéros, logo, traits de coupe, galerie de modèles, tirage vérifiable et export de la liste (CSV) et de la feuille de suivi ; et l'apparence de Noël automatique en décembre. Le QR de vérification et l'installation comme application restent propres au site.

## 3.22.0 — 2026-11-08

### Amélioré
- **Contraste des 9 thèmes mesuré pour de vrai :** un test dans un navigateur mesure le texte contre les pixels réels du fond, en clair et en sombre (WCAG AA), et ce qui échouait a été corrigé.
- Les grands numéros décoratifs des étapes ne sont plus lus par les lecteurs d'écran.

## 3.21.0 — 2026-11-08

### Nouveautés
- **Tirage vérifiable** (page « Tirage ») : tire des numéros dans une plage (avec des numéros à ignorer) pour que chacun puisse le refaire et obtenir le même résultat, grâce à une graine publique. Tout se passe dans le navigateur et « Copier le lien » partage le même tirage.
- La méthode est décrite pas à pas, avec une implémentation de référence qui donne les mêmes numéros que le site.

## 3.20.0 — 2026-11-08

### Nouveautés
- **QR sur chaque billet :** un QR code de vérification dans un coin de chaque billet (modèles d'un seul billet), avec choix du coin et de la taille. Le scanner ouvre une page qui confirme que ce service a émis le code pour ce billet. Il est signé avec une clé que seul le serveur possède ; aucune base de données. Il ne prouve ni le paiement ni un gain.
- Il n'apparaît que si le propriétaire du service configure la clé. Les demandes avec QR sont plafonnées à 10 000 numéros.

## 3.19.0 — 2026-11-08

### Nouveautés
- **Votre marque :** la couleur des numéros (tout modèle ; la couleur de la série l'emporte) et le **logo** de l'association sur chaque billet (PNG ou JPG jusqu'à 2 Mo, modèles d'un seul billet), avec coin et taille (10 à 40 %). Le PNG garde sa transparence.
- Le logo reste seulement dans la session (effacé avec elle et avec « Tout effacer ») et apparaît dans l'aperçu.

## 3.18.0 — 2026-11-08

### Nouveautés
- **Galerie de modèles :** choisissez l'un des quatre dessins (Bosque, Quermesse, Natal et Gala), saisissez titre, organisation, jusqu'à trois lots et date, regardez l'aperçu et cliquez sur « Utiliser ce modèle » : modèle et chiffres sont prêts. Chaque dessin est un billet avec talon.
- Les dessins sont originaux à ce projet, dans la police libre Vera. La police n'a que l'alphabet latin : avec d'autres lettres, un avertissement s'affiche.

## 3.17.0 — 2026-11-08

### Nouveautés
- **Traits de coupe :** une case dans le panneau de la feuille (modèles d'un seul billet) dessine de courts traits dans les marges, dans le prolongement de chaque ligne de coupe. Il faut au moins 3 mm de marge.
- Le **talon** (le numéro deux fois sur chaque billet) fonctionnait déjà : il est maintenant testé et documenté.
- Le **fond perdu** est déjà respecté : si le PDF de Canva a une TrimBox plus petite que la page, le billet est seulement ce qu'elle contient.

## 3.16.0 — 2026-11-08

### Nouveautés
- **Exporter la liste des billets (CSV) :** un fichier pour Excel ou Calc, un billet par ligne (série, numéro et colonnes Nom, Contact et Payé vides), avec préfixes, séries et numéros ignorés.
- **Feuille de suivi des ventes (PDF) :** un tableau A4 à imprimer et remplir à la main (36 billets par page, avec une case « payé »). Dans les langues dont le PDF ne sait pas écrire les lettres, les titres sortent en anglais.
- Rien n'est conservé sur le serveur : la liste vient seulement du formulaire.

## 3.15.0 — 2026-11-08

### Nouveautés
- **Séries et préfixes :** un texte avant les chiffres (A- donne A-0001). Avec plusieurs séries séparées par des virgules, chacune répète la plage et a ses propres PDF. Le préfixe accepte lettres, espace, point, tiret et barre oblique (6 caractères au plus, sans chiffres).
- **Ignorer des numéros :** 13, 100-110 retire ces numéros de la suite (le résumé, les fichiers et la vérification ne comptent que ce qui est imprimé).
- **Une couleur pour chaque série.**
- Tout cela se retrouve aussi dans « Copier le lien » et dans l'aperçu.

## 3.14.0 — 2026-11-08

### Nouveautés
- **Installer comme application (PWA) :** installez le site sur le téléphone ou l'ordinateur ; la coque de l'appli s'ouvre même hors ligne (générer demande toujours le serveur). Un service worker simple ne garde que la page, les fichiers de l'appli et les textes de l'interface, sans jamais toucher à vos fichiers ni aux demandes de génération.

## 3.13.0 — 2026-11-08

### Nouveautés
- **Se souvenir du fichier des chiffres :** qui revient l'année suivante ne le refait pas. Il reste seulement dans votre navigateur (jamais sur le serveur) et sert avec un nouveau modèle ; en choisir un autre le remplace et « Tout effacer » le supprime.
- **Copier le lien :** un bouton qui copie un lien avec les valeurs du formulaire (de, à, mode, maximum par fichier, papier, marge et nom). Qui l'ouvre voit les mêmes valeurs ; les fichiers ne voyagent jamais dans le lien.

## 3.12.0 — 2026-11-08

### Nouveautés
- Pages **Conditions d'utilisation**, **Politique de confidentialité** et **Contact**, avec des liens en pied de page. Ce sont des versions provisoires, à revoir avec un appui juridique avant que le service ne soit payant.
- **Bouton de don** en pied de page : il n'apparaît que si le propriétaire configure le lien. L'e-mail de contact et le nom du responsable viennent aussi de la configuration du serveur, jamais du code.

## 3.11.0 — 2026-11-08

### Nouveautés
- **Entonnoir d'utilisation** dans le panneau d'administration : combien d'événements à chaque étape (session, modèle, chiffres, aperçu, génération, téléchargement) et quelle part de l'étape précédente est arrivée à la suivante. Il montre où les gens abandonnent. Il compte des événements, pas des personnes.

## 3.10.0 — 2026-11-08

### Nouveautés
- Cette page : le **Changelog**, avec tout ce qui change, version par version.
- En **décembre**, le thème visuel automatique est **Noël** (pour qui n'en a jamais choisi). Choisir un autre thème reste mémorisé.

### Amélioré
- Une dépendance de moins sur le serveur (`python-multipart` n'était plus utilisé : les fichiers arrivent en corps brut).

## 3.9.0 — 2026-11-08

### Nouveautés
- Mise en page pensée pour les **grands écrans** (4K, ultra-large) et les **téléphones récents** : en-tête compact et boutons de 44 px.
- L'aperçu montre une image quand le navigateur ne peut pas afficher les PDF dans la page (Chrome sur Android).
- Le panneau d'administration enregistre le **type d'écran** (classe, taille, famille) sans rien conserver de personnel.
- Le service s'appelle lui-même toutes les 10 minutes pour ne pas s'endormir.

## 3.8.0 — 2026-11-08

### Nouveautés
- **Panneau d'administration** (réservé au propriétaire, avec mot de passe) avec graphiques et explications sur le système et l'usage : uniquement des agrégats, jamais de données personnelles.

## 3.7.0 — 2026-11-08

### Nouveautés
- **SEO** : titre, description et texte par page, `robots.txt`, `sitemap.xml` et un vrai 404 pour les pages qui n'existent pas.

## 3.6.0 — 2026-11-08

### Amélioré
- Le site livre **un seul fichier JavaScript**, obscurci et précompressé : ce qui circule est bien plus léger qu'avant.

## 3.5.0 — 2026-11-08

### Nouveautés
- Thème visuel **Matrix Gamer** : pluie de caractères verts et lueur néon.

## 3.4.0 — 2026-11-08

### Amélioré
- Les styles passent à **Sass** et sortent en **un seul CSS**. La structure de la page est la même dans tous les thèmes : un thème ne change que les couleurs et la mise en forme.

## 3.3.0 — 2026-11-07

### Nouveautés
- **Thèmes visuels** : Premiado (le nouveau look par défaut) et sept autres (Quermesse, Arcade, Brutalista, Risografia, Janela 98, Gala et Natal), chacun en clair et en sombre.
- Nouvelle icône de l'application.
