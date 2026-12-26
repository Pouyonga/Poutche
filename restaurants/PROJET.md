# Vidéos courtes pour restaurants
Projet séparé de L'Envers du Business : les règles de la chaîne (rythme, preuves, vouvoiement, Kit) ne s'appliquent pas ici.

## Règles du créateur
- Il ne montre pas son visage et ne filme rien. Contact client uniquement par écrit (email, message Instagram).
- Voix off : il la génère dans ElevenLabs à partir du script fourni, et la dépose dans `audio/voix.mp3`.
- Aucun faux plat IA présenté comme celui d'un vrai restaurant. Photos de clients : seulement avec leur accord.
- Musique : uniquement libre de droits pour un usage commercial (ici, synthétisée par `son.py`).
- Avancer étape par étape et montrer le résultat avant de continuer : 1 démo burger, 2 modèle avec un fichier de config par client, 3 cinq autres démos (pizzeria, africain, sushi, brunch, menu du midi), 4 vente.

## Refaire la démo burger (`01_burger/`)
```
pip install -q soundfile scipy bpy opencv-python-headless pillow
python3 decoupe.py                    # couches du burger
node logo.js && python3 son.py /tmp/son.wav
python3 montage.py apercu <dossier> 0.5 3.6 5.6 8.5 12.5 18    # vérifier avant le rendu
python3 montage.py rendu /tmp/son.wav demo_burger_sans_voix.mp4
```
`scene3d.py` (Blender) ne sert que pour refaire les frites, la boisson ou le steak ; `grade.py` étalonne le steak.
`assets/burger.jpg` : image d'illustration, d'où la mention « Démo · restaurant fictif » dans la vidéo. Ne jamais la réutiliser pour un vrai client.
