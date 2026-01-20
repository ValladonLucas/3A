$(document).ready(function(){
  updatePanier();
});

function traiterPanier(array){ //Converti les prix de personnalisation en chaine de caractere pour l'afficher dans le template
  let temp = array;
  let perso = [];
  let string;
  for(const p of temp){
    for(const v in p.personnalisation){
      if(p.personnalisation[v] > 0){
        perso.push(v);
      }
    }
    string = perso.join(", ");
    p.personnalisation = string;
    perso = [];
  }
  return temp;
}

function updatePanier(){ //Remet a zero le template et affiche tout
  let basket = traiterPanier(getStorage("panier"));
  let template = document.querySelector("#basket");

  $(".ProduitPanier").html("");

  if(basket.length > 0){
    for(const i of basket){
      let clone = document.importNode(template.content, true);
      if(i.personnalisation == null){
        i.personnalisation = "";
      }
      
      newContent = clone.firstElementChild.innerHTML
          .replace(/{id}/g, i.produit.id)
          .replace(/{order}/g, i.order)
          .replace(/{image}/g, i.produit.image)
          .replace(/{produit}/g, i.produit.name)
          .replace(/{quantite}/g, i.quantite)
          .replace(/{personnalisation}/g, i.personnalisation)
          .replace(/{prix}/g, i.produit.price*i.quantite);
  
      clone.firstElementChild.innerHTML = newContent;
      document.querySelector(".ProduitPanier").append(clone);
    }
    $("#commandeBouton").css("display", "block");
  }
  else{
    $("#PanierVide").html("Votre panier est vide... Allez donc sur notre page d'acceuil pour corriger cela");
    $("#commandeBouton").css("display", "none");
  }
}

function supprimerArticle(order){
  $("#"+order).hide();
  temp = getStorage("panier");
  temp.splice(order, order+1)
  temp_JSON = JSON.stringify(temp);
  localStorage.setItem("panier", temp_JSON);

  if(getStorage("panier").length == 0){
    $("#PanierVide").html("Votre panier est vide... Allez donc sur notre page d'acceuil pour corriger cela");
  }
  update();
  updatePanier();
}

function diminuerQuantite(order){
  let temp = getStorage("panier");
  if(temp[order].quantite == 1){
    supprimerArticle(order);
  }
  else{
    temp[order].quantite--;
    temp_JSON = JSON.stringify(temp);
    localStorage.setItem("panier", temp_JSON);
  }
  updatePanier();
}

function augmenterQuantite(order){
  let temp = getStorage("panier");
  temp[order].quantite++;
  temp_JSON = JSON.stringify(temp);
  localStorage.setItem("panier", temp_JSON);
  
  updatePanier();
}

function commander(){
  sessionStorage.setItem("prixPanier", calculPrixTot());
  window.location.assign("commande.html");
}

function calculPrixTot(){
  let prixTot = 0;
  let temp = getStorage("panier");
  for(const a of temp){
    prixTot = prixTot + a.produit.price*a.quantite;
  }
  return prixTot.toFixed(2);
}