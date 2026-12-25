# Reprise : lot 3 (écrit le 25 décembre 2026)

**Vidéos à faire** (18 h) : V24 Tesla (ven. 26 février 2027), V27 Decathlon (mar. 9 mars), V29 Œufs de Pâques et cacao (mar. 16 mars, avant Pâques le 28).
Stock prêt : V10 à V23, V25, V26, sauf V12 GiFi (autre session, ne pas toucher). Lots 1 et 2 livrés.

## Étapes, dans cet ordre
1. Pour chaque sujet : filtre des 3 questions (CLAUDE.md), documents officiels trouvés, titre et idée de miniature.
2. Donner au créateur UNE seule liste d'images pour les trois vidéos (5 éléments par vidéo au plus, liens Pexels directs, portraits expressifs pour les miniatures). Puis attendre.
3. Fabriquer les trois, un seul message de points faibles avant livraison, livrer au fur et à mesure.

## Précautions sur les sujets
- **V24 Tesla** : la fin de V23 Coca-Cola dit « Vendredi, on ouvre les comptes de Tesla ». Garder ce sujet et cette date, ou prévenir le créateur. L'angle « la fin de la folie » est à refaire : partir de ce que perd l'automobiliste français (prix, revente, assurance), documents à l'appui.
- **V27 Decathlon** : la fin de V26 dit « Mardi, on ouvre les comptes de Decathlon ». Garder ce sujet et cette date. Titre actuel trop neutre (« le vrai business de… ») : en trouver un dans les deux formats de CLAUDE.md.
- V28 Assurance téléphone (ven. 12 mars) viendra au lot 4 : source déjà repérée dans PLAN_EDITORIAL.md (ACPR, mars 2024). V27 peut l'annoncer à la fin.
- **V29 Œufs de Pâques** : ne pas copier « L'étrange chute de Lindt » (Thibaut Dcode) ; angle = le prix payé en rayon.

## Méthode qui marche (pour économiser les crédits)
- Copier `videos/25_ubereats/` comme modèle : `ecrire.py`, `captures.sh`, `docs.py`, `tableau.js`, `phrase.js` (version corrigée), `pdfcap.py`, `monter.py`, `aper.sh`, `textes.py`, `kit.json`.
- Voix : une vidéo après l'autre (en parallèle, ElevenLabs refuse : erreur 429).
- Mixkit : `licences_mixkit.sh` AVANT le montage ; un fichier 1080p qui répond 403 est restreint.
- Aperçus : `bash aper.sh` (un par plan, environ 1 min 20), regarder toutes les planches `sec/pl0*.jpg`, corriger, puis refaire seulement les plans changés (`bash aper.sh 12 45`).
- Texte sur photo : jamais une couleur vive sur un fond de la même couleur (utiliser `tx`, blanc), jamais sur un logo.
- Rendus : l'un après l'autre en arrière-plan, environ 20 min par vidéo, puis `livrer.py`. Pas d'autre gros calcul en même temps.
- Miniature : on doit comprendre le sujet SANS lire (la première version de V22, un homme qui pleure sur un canapé, a été refusée). Noter honnêtement.
- Kit : slug `0a73b24d-3b54-4f47-845a-6fca61316ec3` ; morceaux de 12 Mo, 4 ou 5 par envoi ; relire `channel/plan` juste avant d'écrire (`ifVersion`).
- **Place dans le Kit : 827 Mo sur 1 074, soit deux vidéos de plus.** Avant la troisième, demander au créateur quelles vidéos sont déjà programmées sur YouTube et retirer seulement leurs fichiers mp4.

## À rappeler au créateur
- Vérifier avant sortie : prix Netflix (19 janvier), prix iPhone et Apple c. Epic (16 février), taxe sodas 2027 (23 février), tarifs Uber Eats (2 mars), prix et procès Epson (5 mars).
- Remplacer la miniature du ski avant le 2 février.
