var peluchePerso;


function findById(array, id){ //Trouve la peluche qu'on doit personnaliser
    for(let i of array){
        if(i.id == id){
            peluchePerso = new Peluche(i,1,null, 0);
        }
    }
    affichagePersonnalise();
}


function affichagePersonnalise(){
    document.querySelector("#nomPersonnalisation").innerHTML = peluchePerso.produit.name;
    document.querySelector("#prixPersonnalisation").innerHTML = peluchePerso.produit.price;



    imagePersonnalisation = new Image(); //Charge l'image de la peluche
    imagePersonnalisation.src = peluchePerso.produit.image;
    imagePersonnalisation.onload = function(){
        context.drawImage(imagePersonnalisation,0,0,imagePersonnalisation.width,imagePersonnalisation.height,0,0,id.width,id.height);
    };
}

$(document).ready(function(){
    let produit_id = new URLSearchParams(window.location.search).get("id"); //Recupère l'ID du produit à personnaliser
    openJSONArray("../json/produits.json", Produit, findById, produit_id); //Stock le produit

    id = document.getElementById("canvasPersonnalisation");
    context = id.getContext("2d");

    personnalisation = {
        chapeau: 0,
        bouclier: 0,
        epee: 0,
    };
    //Precharge les image de personnalisation
    let epee = new Image();
    epee.src = "../image/epee.png";

    let chapeau = new Image();
    chapeau.src = "../image/chapeau.png";

    let bouclier = new Image();
    bouclier.src = "../image/bouclier.png";

    imageArray = [];

    //Trigger les cases de personnalisation
    $("#chapeauP").change(function(){
        let coordonne = [peluchePerso.produit.head.x,peluchePerso.produit.head.y];
        let taille = [133.3,88.83];
        if($("#chapeauP").prop("checked")){
            personnalisation.chapeau = 2;

        }
        else{
            personnalisation.chapeau = 0;
        }
        arrayDraw(chapeau,coordonne, taille, $("#chapeauP").prop("checked"));
    });
    $("#epeeP").change(function(){
        let coordonne = [peluchePerso.produit.rightArm.x,peluchePerso.produit.rightArm.y];
        let taille = [162.5,144,75];
        if($("#epeeP").prop("checked")){
            personnalisation.epee = 3;

        }
        else{
            personnalisation.epee = 0;
        }
        arrayDraw(epee, coordonne, taille, $("#epeeP").prop("checked"));
    });
    $("#bouclierP").change(function(){
        let coordonne = [peluchePerso.produit.leftArm.x,peluchePerso.produit.leftArm.y];
        let taille = [162.5,144,75];
        if($("#bouclierP").prop("checked")){
            personnalisation.bouclier = 4;

        }
        else{
            personnalisation.bouclier = 0;
        }
        arrayDraw(bouclier, coordonne, taille, $("#bouclierP").prop("checked"));
    });
    //change le prix selon la quantite
    $("#quantiteSelecteur").change(function(){
        setPrice();
    });
    
})

function draw(){//Fonction qui redessine tous le canvas à chaque changement de personnalisation
    context.drawImage(imagePersonnalisation,0,0,imagePersonnalisation.width,imagePersonnalisation.height,0,0,id.width,id.height);
    for(const i of imageArray){
        let p = i[0];
        let x = i[1][0];
        let y = i[1][1];
        let w = i[2][0];
        let h = i[2][1];
        context.drawImage(p,0,0,p.width,p.height,x,y,w,h);
    }
}

function arrayDraw(image,coordonne,taille, checked){
    if(checked){
        imageArray.push([image,coordonne, taille]);
    }
    else{
        index = imageArray.findIndex(function(value){
            return value[0] === image;
        });
        imageArray.splice(index,1);
    }
    draw();
    peluchePerso.personnalisation = personnalisation;
    setPrice();
}

function ajoutPanier(){
    peluchePerso.quantite = $("#quantiteSelecteur").val();

    var temp = getStorage("panier");
    peluchePerso.order = temp.length;

    if(temp.length > 0){
        for(var i = 0; i<temp.length; i++){
            if(temp[i].produit.id == peluchePerso.produit.id && temp[i].personnalisation == peluchePerso.personnalisation){
                temp[i].quantite = parseInt(temp[i].quantite) + 1;
            }
            else{
                temp.push(peluchePerso);
                break;
            }
        }
    }
    else{
        peluchePerso.produit.price = $("#prixPersonnalisation").text();
        temp.push(peluchePerso);
    }
    temp_JSON = JSON.stringify(temp);
    localStorage.setItem("panier", temp_JSON);
    window.location.href = "Panier.html"
}

function setPrice(){
    let prixTot = peluchePerso.produit.price*$("#quantiteSelecteur").val();
    for(const p in peluchePerso.personnalisation){
        prixTot = prixTot + peluchePerso.personnalisation[p];
    }
    $("#prixPersonnalisation").text(prixTot.toFixed(2));
}


