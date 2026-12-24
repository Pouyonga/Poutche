# Vraies captures de sites, phrase surlignée. usage : bash captures.sh [filtre]
c(){ LARGEUR=${4:-900} timeout 55 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" >/dev/null 2>/tmp/cap_$1 && echo "ok $1" || echo "ECHEC $1 $(tail -c 150 /tmp/cap_$1)"; }
export -f c
N=https://www.newyorker.com/magazine/2011/10/03/house-perfect
A=https://www.ikea.com/au/en/customer-service/knowledge/articles/873gg66g-gcec-4bc0-b07c-6e34d29d6111.html
M=https://ikeamuseum.com/en/explore/the-story-of-ikea/do-you-speak-hot-dog/
S=https://www.stern.nyu.edu/experience-stern/faculty-research/hui-mobilead-increase-spending
P=https://www.ikea.com/fr/fr/p
F=https://www.pointsdevente.fr/
cat <<L | grep -E "${1:-.}" > /tmp/caps20.txt; xargs -d '\n' -P 4 -I{} bash -c '{}' < /tmp/caps20.txt
c n_wallet "$N" "Now it’s the famous Open the Wallet section"
c n_unplanned "$N" "unplanned purchasing"
c n_aisle "$N" "The Main Aisle is supposed to curve every fifty feet or so, to keep the customer interested"
c n_auto "$N" "is called an Autobahn—a big, boring mistake"
c n_bin "$N" "should always be able to see the next bin of bags"
c n_addon "$N" "This we would call an ‘add-on"
c n_bulla "$N" "to create the impression of volume and, therefore, inexpensiveness"
c n_rien "$N" "the thinking being that IKEA shoppers buy either nothing or a lot"
c n_sten "$N" "consciously guides you through the store in order to make you buy as much as possible"
c au "$A" "winding pathways that encourage our customers to explore and continue shopping" 900
c m_half "$M" "He insisted that an IKEA hot dog should cost far less, even half as much" 900
c m_forget "$M" "he would bellow when he heard such nonsense" 900
c m_poche "$M" "They should cost no more than the loose change in people’s pockets" 900
c s_55 "$S" "Traveling an additional 55 feet in the store generates around" 900
c s_coupon "$S" "results in a substantial increase in unplanned spending" 900
c p_billy "$P/billy-bibliotheque-blanc-20522046/" "" 1300
c p_gurli "$P/gurli-housse-de-coussin-bleu-vif-50598775/" "" 1300
c p_samla "$P/samla-boite-transparent-40102978/" "" 1300
c p_fejka "$P/fejka-plante-artificielle-interieur-exterieur-a-accrocher-monstera-20608403/" "" 1300
c p_glimma "$P/glimma-bougie-chauffe-plat-non-parfumee-50097995/" "" 1300
c d_60 "https://www.deseret.com/2012/1/30/20248434/trapped-by-ikea-how-retail-space-makes-you-buy-more/" "something in the order of 60 percent of purchases at IKEA" 900
c l_deny "https://www.thelocal.se/20110123/31590" "Ikea has denied the findings" 900
c i_titre "https://www.ingka.com/newsroom/ikea-to-build-two-kilometre-long-store-that-is-impossible-to-get-lost-in/" "impossible to get lost in" 1100
c r_365 "https://www.ikea.com/fr/fr/customer-service/returns-claims/return-policy/" "365 jours pour retourner votre produit" 1000
c j_188 "https://www.republik-retail.fr/strategie-retail/enseignes/ameublement-dans-un-marche-sous-tension-quels-acteurs-tirent-vraiment-leur-epingle-du-jeu.html" "3,5 achats par client en 2024" 900
c j_joko "https://www.republik-retail.fr/strategie-retail/enseignes/ameublement-dans-un-marche-sous-tension-quels-acteurs-tirent-vraiment-leur-epingle-du-jeu.html" "de 206 € à 188 €" 900
L
