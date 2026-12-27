// Meilleure version de chaque vidéo d'après le cabinet (24 avis)
const t7=require('./versions/tour7.js'),t8=require('./versions/tour8.js');
module.exports=x=>{const a=t7(x),b=t8(x);return{parfums:b.parfums,ikea:a.ikea,ecoles:b.ecoles,tesla:b.tesla,ubereats:a.ubereats,assurance:a.assurance,lunettes:a.lunettes,temu:b.temu}};
