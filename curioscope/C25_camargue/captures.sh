# vraies captures de sites : bash captures.sh [filtre] (nom|url|phrase|largeur)
cat <<Y | grep -E "${1:-.}" | xargs -P4 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; SURLIGNE="#ffd08a" LARGEUR=${4:-540} timeout 80 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
d_palu|https://pmc.ncbi.nlm.nih.gov/articles/PMC2876767/|malaria epidemic occurred in 1943|
d_picon|https://revue-progressistes.org/2016/07/02/la-camargue-histoire-de-la-construction-sociale-et-symbolique-dun-espace-naturel-par-bernard-picon/|1859 : achèvement de la digue à la mer; 1869 : achèvement des digues du Rhône|
d_evap|https://revue-progressistes.org/2016/07/02/la-camargue-histoire-de-la-construction-sociale-et-symbolique-dun-espace-naturel-par-bernard-picon/|1200mm d’évaporation, 500 mm de pluie|
d_proces|https://revue-progressistes.org/2016/07/02/la-camargue-histoire-de-la-construction-sociale-et-symbolique-dun-espace-naturel-par-bernard-picon/|Après un procès en 1906, qui n’aura rien réglé|
d_marquis|https://revue-progressistes.org/2016/07/02/la-camargue-histoire-de-la-construction-sociale-et-symbolique-dun-espace-naturel-par-bernard-picon/|ceinture à jamais inviolable|
d_envahi|https://pmc.ncbi.nlm.nih.gov/articles/PMC5849416/|regularly invaded by mosquitoes from Camargue|
d_ha|https://revue-progressistes.org/2016/07/02/la-camargue-histoire-de-la-construction-sociale-et-symbolique-dun-espace-naturel-par-bernard-picon/|un vaste marais salant sur 30000ha|
d_cnes|https://cnes.fr/projets/geoimage/paca-fos-sur-mer-un-complexe-industrialo-portuaire-de-1er-rang-en-profondes-mutations|10 000 ha|
Y
# fiches INA
while IFS='|' read n u p; do node capture_ina.js "$n" "$u" "$p" & done <<Z
d_moust|https://fresques.ina.fr/rivages-heraultais/fiche-media/HERAUL00107/la-grande-motte.html|royaume des moustiques
d_cabanes|https://fresques.ina.fr/rivages-heraultais/fiche-media/HERAUL00068/la-grande-motte-avant-les-amenagements-touristiques.html|pêcheurs d'anguilles
d_sable|https://fresques.ina.fr/rivages-heraultais/fiche-media/HERAUL00107/la-grande-motte.html|6 millions de m3 de sable et de boue
d_fos|https://fresques.ina.fr/sudorama/fiche-media/00000000085/un-nouveau-port-a-fos.html|le Groupe central de Fos
d_feu|https://fresques.ina.fr/sudorama/fiche-media/00000000012/le-parc-naturel-regional-de-camargue-et-ses-defis.html|l'incendie des bureaux du parc
Z
wait
