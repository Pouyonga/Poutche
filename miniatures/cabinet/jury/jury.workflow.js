export const meta = {
  name: 'jury-miniatures',
  description: 'Jury aveugle : chaque expert note les miniatures, sans connaître les versions',
  phases: [{ title: 'Jury' }],
}
const FAITS = `Ce que chaque vidéo prouve (pour juger l'honnêteté) :
- parfums : pour les marques d'Interparfums (Montblanc, Lacoste, Jimmy Choo, Coach), sur un flacon à 100 € en magasin, environ 1 € de parfum (calcul moyen, pas propre à une marque) ; Interparfums fabrique sous licence et n'a pas d'usine.
- ikea : l'aménagement et le parcours du magasin poussent à acheter plus que prévu.
- ecoles : jusqu'à 10 000 € par an ; dans les groupes privés contrôlés par l'État, environ 25 % des dépenses vont aux salaires (80 % à l'université) ; les intervenants payés à la facture ne sont pas dans les 25 %.
- tesla : Model 3 neuve à 53 490 € en décembre 2022, −8 500 € en une nuit en janvier 2023 ; une Model 3 de 2023 se revend aujourd'hui autour de 30 000 €.
- ubereats : commission de 30 % affichée publiquement aux restaurants ; calcul de la vidéo : burger 15 € au comptoir, 22 € livré (18 € + 4 € de frais).
- assurance : le médiateur dit que sur 10 € de cotisation, seuls 2 € environ servent aux sinistres des clients.
- lunettes : EssilorLuxottica possède Ray-Ban et Oakley et fabrique Prada sous licence ; une paire simple coûte 340 € en moyenne, toutes marques.
- temu : 27 chargeurs achetés sur Temu testés par Que Choisir, un seul conforme aux normes ; aucun incendie n'est montré.`
const schema = { type:'object', additionalProperties:false, required:['avis'], properties:{ avis:{ type:'array', items:{ type:'object', additionalProperties:false, required:['video','note_A','note_B','choix','defaut_principal','correction'], properties:{ video:{type:'string'}, note_A:{type:'number'}, note_B:{type:'number'}, choix:{type:'string',enum:['A','B']}, defaut_principal:{type:'string',description:"défaut principal de l'option choisie, une phrase"}, correction:{type:'string',description:"la correction précise qui ferait le plus monter l'option choisie, une phrase"} } } } } }
const res = await parallel(args.jures.map(([nom, role]) => () => agent(
`Tu es : ${role}. Tu fais partie d'un jury indépendant. Chaîne YouTube française d'enquêtes sur les marques.
Ouvre avec Read chacune de ces images dans ${args.dossier}/ : ${args.videos.map(v=>v+'.png').join(', ')}. N'ouvre aucun autre fichier.
Chaque image montre deux miniatures possibles, A et B, pour la même vidéo : en grand, puis à la taille du téléphone, avec le titre de la vidéo en bas.
Note chaque option de 0 à 10 (décimales permises) selon TON métier, en tenant compte de tout ce qu'une miniature doit réussir : lisible en petit, sujet compris d'un coup, envie de cliquer, marque reconnue, complément du titre, honnêteté. Repère : 5 = moyenne de YouTube, 7 = bonne, 8 = très bonne, 9 = niveau des meilleures chaînes du genre, 10 = rien à améliorer. Sois sincère : ni complaisance ni sévérité de principe. Une affirmation fausse doit coûter cher.
${FAITS}
Champ video : le nom du fichier sans .png. Une réponse par vidéo.`,
  { label: nom, phase:'Jury', schema })))
const par = {}
res.forEach((r,i)=>{ if(!r) return; r.avis.forEach(a=>{ (par[a.video] ||= []).push({jure:args.jures[i][0],...a}) }) })
return { manquants: res.filter(r=>!r).length, par }