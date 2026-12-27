# vraies captures de sites : bash captures.sh (nom|url|phrase|largeur)
cat <<L | grep -E "${1:-.}" | xargs -P5 -d '\n' -I{} sh -c 'IFS="|"; set -- $1; LARGEUR=${4:-760} timeout 80 node ../../fabrique/capture_web.js "$2" assets/$1.png "$3" 2>&1 | sed "s/^/$1 : /"' _ {}
d_loi|https://www.alberta.ca/rats|It is illegal to own pet rats in Alberta|900
d_pop|https://www.alberta.ca/rats|does not mean we never get rats|900
d_blanc|https://www.alberta.ca/history-of-rat-control-in-alberta|white rats can only be kept by zoos|900
d_nature|https://www.alberta.ca/history-of-rat-control-in-alberta|It cannot survive in natural areas|900
d_hist|https://www.alberta.ca/history-of-rat-control-in-alberta|Norway rats were first discovered on a farm in Alberta near Alsask|900
d_1775|https://www.alberta.ca/history-of-rat-control-in-alberta|were introduced to the east coast around 1775|900
d_15|https://www.alberta.ca/rat-control-methods|could produce 15,000 offspring in a year|900
d_arsenic|https://www.alberta.ca/history-of-rat-control-in-alberta|some 63,600 kg of 73% arsenic trioxide tracking powder|900
d_inform|https://www.alberta.ca/history-of-rat-control-in-alberta|Some residents were not informed that arsenic was being used|900
d_specimen|https://www.alberta.ca/history-of-rat-control-in-alberta|Preserved rat specimens were distributed|900
d_lloyd|https://www.alberta.ca/history-of-rat-control-in-alberta|it straddles the Alberta-Saskatchewan border|900
d_creuse|https://www.alberta.ca/rat-control-methods|In some cases, rats are dug out|900
d_forme|https://www.alberta.ca/history-of-rat-control-in-alberta|also assisted with training|900
d_1963|https://www.alberta.ca/history-of-rat-control-in-alberta|Saskatchewan initiated their own rat control program in 1963|900
d_1920|https://www.alberta.ca/history-of-rat-control-in-alberta|Rats entered Saskatchewan in the 1920s|900
d_plaque|https://worksinprogress.co/issue/albertas-war-on-rats/|tracing the car in the background by its license plate|900
d_queue|https://www.alberta.ca/rodents-mistaken-for-rats|flattened tail|900
d_route|https://www.alberta.ca/identifying-rats|probably is a muskrat|900
d_recycl|https://wildlife.org/why-are-there-no-rats-in-alberta/|a couple of infestations at recycling plants|900
d_hitch|https://wildlife.org/why-are-there-no-rats-in-alberta/|come across the border as hitchhikers in vehicles|900
d_ab|https://www.canada.ca/fr/patrimoine-canadien/services/symboles-provinciaux-territoriaux-canada/alberta.html|661 190|900
d_stat|https://www.alberta.ca/rat-control-program-statistics|Rat Control Program|900
L
