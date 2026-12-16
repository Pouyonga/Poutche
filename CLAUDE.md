# L'Envers du Business : mémo de reprise (à lire en premier)

Chaîne YouTube sans visage, en français : « business et économie expliqués ». Objectif : monétisation d'ici mars 2027.
Rôle de Claude : agence complète (recherche, script, voix, montage, miniature, Shorts, kit de publication, analyse des stats).

## Règles fixes
- Une seule version du titre et de la miniature par vidéo (pas de test A/B).
- Uniquement des sujets forts (marques connues + chiffre choc). Idées restantes : Lidl, youtubeur (combien il gagne), iPhone, low-cost.
- Style 2 « premium » obligatoire : couleurs vives, la mascotte Sou, des stickers et du mouvement (cahier des charges : `style2/CAHIER_PREMIUM.md`).
- Sources : 3 dans la description, les autres dans le commentaire épinglé.
- Git : ne pousser que sur la branche `ccr-30343194-and9l6`. Pas de PR.
- Ne jamais demander de clé API dans le chat (la clé ElevenLabs est déjà enregistrée sur l'environnement).

## Production (étapes et fichiers modèles)
1. Script : `<sujet>/SCRIPT.md`, sections numérotées, avec une promesse à 20 s et des boucles ouvertes. Modèle : `shein/SCRIPT.md`.
2. Voix : ElevenLabs `/v1/text-to-speech/aQROLel5sQbj1vuIVi6B/with-timestamps` (voix Nicolas, modèle `eleven_v4`), header `xi-api-key: proxy-injected`. Une section = un mp3 + l'alignement → `words.json`. Environ 6 à 10 k caractères par vidéo, sur un quota de 131 k par mois.
3. Montage : `shein/video/shein.py` est le modèle le plus abouti (utilise `style2/gfx2.py` et `style2/render2.py`). Rendu PIL → ffmpeg en 1080p30, sur 4 processus.
4. Mixage : `shein/video/mix_shein.py` (musique et SFX réutilisés depuis `black_friday/audio/`, ducking, −14 LUFS).
5. Sous-titres : `shein/video/srt.py`.
6. Miniature : `marque/miniature_shein.py` comme modèle (fichier de sortie : `<sujet>/miniature.png`).
7. Shorts : `style2/short_shein.py` réutilise la voix existante, donc aucun crédit ElevenLabs.
8. Publication : `<sujet>/PUBLICATION.md` (titre, description, tags, chapitres, commentaire épinglé, date).
9. Kit : artifact https://claude.ai/artifact/2HrkJzmobQ9yckRkoTbXEi (source : `kit/kit.html`). Base de données : `videos/{id}` (+ `videos/{id}/stats` J1…) et `channel/main`. Les vidéos sont découpées en morceaux de 12 Mo publiés dans `fichiers/`. **Plafond 256 Mio par version : le kit est presque plein** (≈ 2 Mio libres après Lidl). Pour chaque nouvelle vidéo, retirer d'abord les fichiers d'une vidéo déjà publiée (paramètre `remove`) ; réencoder en `-preset slow -crf 23 -tune animation` (≈ 53 Mo pour 5:30).

## Vidéos faites
| # | Sujet | Style | Date de publication |
|---|-------|-------|-----|
| V01 | Black Friday | 1 | 17 nov. 2026 (miniature C en ligne) |
| V02 | GTA 6 | 1 | 20 nov. |
| V03 | McDonald's | 2 | 24 nov. |
| V04 | Shein (+ 2 Shorts) | 2 premium | produite le 27 nov., **jamais mise en ligne** → sortie ven. 18 déc. 18 h |
| V05 | Lidl (+ 1 Short) | 2 premium | produite le 16 déc. (5:32) → sortie mar. 22 déc. 18 h, Short jeu. 24 déc. 12 h |

Stats J+1 de V01 : 23 vues, CTR 1,3 %, durée moyenne de visionnage 2:18 (34 %), 87 % du trafic vient des suggestions.

## Rythme (décidé le 15 déc. 2026)
- Objectif 2 vidéos par semaine (mardi + vendredi 18 h), **minimum non négociable : 1 le mardi**.
- Toujours 2 vidéos d'avance. Si l'avance tombe à 0 : on coupe les Shorts, jamais la vidéo longue.
- 1 Short par vidéo longue (2 seulement si c'est sans effort).
- Scripts écrits par lots de 3-4 ; une session de production par vidéo.
- Bilan sérieux après ~20 vidéos (fin mars 2027) ; d'ici là on juge la régularité, pas les vues.

Stats 28 jours au 14 déc. : 77 vues, 2,3 h, +1 abonné. McDonald's (style 2) : CTR 3,87 %, 56 % regardé, vues quotidiennes. GTA 6 : CTR 0,64 % sur 1 092 impressions → miniature à changer (règle des 2 %).

## Prochaine étape
1. Publier V04 Shein le vendredi 18 déc. (fiche à jour : `shein/PUBLICATION.md`) + Shorts 19 et 21 déc.
2. V05 Lidl : produite (fiche `lidl/PUBLICATION.md`, kit à jour), sortie mardi 22 déc. 18 h + Short jeu. 24 déc. 12 h.
3. Ensuite : écrire 3 scripts d'un coup (iPhone, youtubeur, low-cost) pour reconstituer l'avance.
