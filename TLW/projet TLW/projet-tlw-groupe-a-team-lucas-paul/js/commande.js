const LAT = 45.761076;
const LONG = 4.853692499999999;
const token = "pk.eyJ1IjoiYmFla2VsYW5kIiwiYSI6ImNrdmsyMnNrZzBhZ2oydnVnZ2J4ZDI1ZGMifQ.uPmtE-DCnsV18UWp2zs31A";

$(document).ready(function(){
    setDocument();
    $("#adresseLivraison-select").on("change", function(){
        setForm(this.value);
    });
    $("#dateDeLivraison-input").on("change", function(){
        calculPrixTemps(this.value);
    });
});

function setDocument(){ //Affiche les adresses de l'utilisateur si il est connecte
    $("#prix-article").text(sessionStorage.getItem("prixPanier"));
    if(localStorage.getItem("connected") == 'true'){
        $("#adresseLivraison-select").css("display","block");
        adresse = JSON.parse(localStorage.getItem("adress"));
        for(const i of adresse){
            $("#adresseLivraison-select").append($('<option>', {
                value: i.id,
                text: i.nom
            }));
        }
    }
}

function setForm(value){ //Preremplie le formulaire selon l'adresse selectionne
    if(value >= 0 ){
        coordonne = getStorage("coordonne");
        adresse = getStorage("adress")[value];

        $("#NomCommande").val(coordonne[0]);
        $("#PrenomCommande").val(coordonne[1]);
        $("#EmailCommande").val(coordonne[2]);
        $("#TelephoneCommande").val(coordonne[3]);
        $("#AdresseCommande").val(adresse.adresse);
        $("#CdAdresseCommande").val(adresse.complement);
        $("#CodePostalCommande").val(adresse.zipcode);
        $("#VilleCommande").val(adresse.ville);
        $("#PaysCommande").val(adresse.pays);

        adresse = $("#AdresseCommande").val() + " " + $("#CdAdresseCommande").val() + " " + $("#CodePostalCommande").val() + " " + $("#VilleCommande").val() + " " + $("#PaysCommande").val();
        calculDistance(adresse);
        $("#bouton-adresse").css("display","none");
    }
}

function calculDistance(adresse){ //calcul la distance entre l'adresse et notre siege social
    adresseURL = encodeURI(adresse);
    fetch("https://api.mapbox.com/geocoding/v5/mapbox.places/" + adresseURL +".json?access_token=" + token + "&limit=1") //convertie l'adresse en coordonne
        .then(function(response){
            return response.json();
        })
        .then(function(json){
            let coordonne = json.features[0].geometry.coordinates;
            fetch("https://api.mapbox.com/directions/v5/mapbox/driving/" + LONG + "," + LAT + ";" + coordonne[0] + "," + coordonne[1] + "?access_token=" + token) //Calcul la distance
                .then(function(response){
                    return response.json();
                })
                .then(function(json2){
                    calculPrixDistance(json2.routes[0].distance);
                });
        });
}
    
function calculPrixDistance(distance){ //calcul les frais de livraison
    if(distance > 20000){
        $(".affichage-livraison").css("display","block");
        $("#prix-livraison").text(parseInt(5+0.07*(distance/1000)));
        $(".affichage-prixTotal").css("display", "block");
        let prixTotal = parseInt($("#prix-article").text()) + parseInt($("#prix-livraison").text()) + parseInt($("#prix-livraisonExpress").text());
        $("#prix-total").text(prixTotal);
    }
}

function calculPrixTemps(date){ //Gère tout ce qui concerne les frais de livraison express
    var livraison = new Date(date)
    var today = new Date();
    var difference = Math.ceil((livraison - today) / (1000*60*60*24));

    if(difference < 0){ //Date invalide
        $("#dateDeLivraison-input").css("border-color", "red");
        $("#dateDeLivraison-input").css("background-color", "#EE8D78");
        $("#dateDeLivraison-text").text("Choissez une date valide : ");
        $("#dateDeLivraison-text").css("color", "red");
        $(".affichage-livraisonExpress").css("display", "none")
        $("#prix-livraisonExpress").text("");
    }
    else if(difference < 3){
        $("#dateDeLivraison-input").css("border-color", "#FFFFFF");
        $("#dateDeLivraison-input").css("background-color", "#FFFFFF    ");
        $("#dateDeLivraison-text").text("Date de livraison souhaitée : ");
        $("#dateDeLivraison-text").css("color", "black");
        $(".affichage-livraisonExpress").css("display", "block")
        $("#prix-livraisonExpress").text("8");
    }
    else{
        $("#dateDeLivraison-input").css("border-color", "#FFFFFF");
        $("#dateDeLivraison-input").css("background-color", "#FFFFFF");
        $("#dateDeLivraison-text").text("Date de livraison souhaitée : ");
        $("#dateDeLivraison-text").css("color", "black");
        $(".affichage-livraisonExpress").css("display", "none")
        $("#prix-livraisonExpress").text("0");
    }
}

function validationCommande(){ //Affiche les différents frais
    if(checkForm()){
        let adresse = $("#AdresseCommande").val() + " " + $("#CdAdresseCommande").val() + " " + $("#CodePostalCommande").val() + " " + $("#VilleCommande").val() + " " + $("#PaysCommande").val();  
        calculPrixTemps($("#dateDeLivraison-input").val());
        calculDistance(adresse);
        document.querySelector('#recapiluatif-commande').scrollIntoView({ behavior: 'smooth'});
        $("#boutonCommander").css("display","block");
    }
}

function checkForm(){ //Pour eviter le rechargement de la page je suis obligé d'enlever la propriete submit de la form, mais les elements requiered ne sont pas verifé avant le onclick d'ou la necessité de cette fonction
    let valid = true;

    if($("#NomCommande").val() == ""){
        valid = false;
    }
    else if($("#PrenomCommande").val() == ""){
        valid = false;
    }
    else if($("#EmailCommande").val() == ""){
        valid = false;
    }
    else if($("#TelephoneCommande").val() == ""){
        valid = false;
    }
    else if($("#TelephoneCommande").val() == ""){
        valid = false;
    }
    else if($("#CodePostalCommande").val() == ""){
        valid = false;
    }
    else if($("#AdresseCommande").val() == ""){
        valid = false;
    }
    else if($("#VilleCommande").val() == ""){
        valid = false;
    }
    else if($("#PaysCommande").val() == ""){
        valid = false;
    }
    else if($("#dateDeLivraison-input").val() == ""){
        valid = false;
    }

    return valid;
}

function commande(){ //Remet le panier a zero pour simuler la commande (A faire : sauvarger la commande si utilisateur connecte)
    localStorage.removeItem("panier");
    window.location.assign("index.html");
}
