class Login {
    constructor(email, password, adresse){
        this.email = email;
        this.password = password;
        this.adresse = adresse;
    }
}

function checkInArray(array, value){ //Verifie si le mot de passe correspont à un utilisateur et met en localstorage les coordonnées
    for(let i of array){
        if(JSON.stringify(i.email) == JSON.stringify(value.email) && JSON.stringify(i.password) == JSON.stringify(value.password)){
            localStorage.setItem("connected", true);
            adresse_JSON = JSON.stringify(i.adresse);
            localStorage.setItem("adress", adresse_JSON);
            coordonne_JSON = JSON.stringify([i.nom, i.prenom, i.email, i.numero]);
            localStorage.setItem("coordonne", coordonne_JSON);

            $("#myModal").css("display", "none");
            $("#Email").css("border-color", "#000000");
            $("#Password").css("border-color", "#000000");
            $("#invalidConnexion").text("");
        }
    }
    if(localStorage.getItem("connected") == 'false'){ //Si mauvais mdp
      $("#Email").css("border-color", "red");
      $("#Password").css("border-color", "red");
      $("#invalidConnexion").text("Mot de passe ou identifiant incorrect");
    }
    update();
}

function connexion(){ //Met en place la connection
    var email = document.getElementById("Email").value;
    document.getElementById("Email").value = "";

    var password = document.getElementById("Password").value;
    document.getElementById("Password").value = "";

    openJSONArray("../json/connexion.json", Login, checkInArray, new Login(email, password, null));
    update();
}

function update(){ //Modifie l'affichage en fonction du localStorage(Connexion et panier)
    if(localStorage.getItem("connected") == 'true'){
      $("#connexionButton").unbind();
      $("#connexionButton").text("Deconnexion");
      $("#connexionButton").click(function(){deconnexion()});
    }
    else{
      $("#connexionButton").unbind();
      $("#connexionButton").text("Connexion");
      $("#connexionButton").click(function(){
        $("#myModal").css("display", "block");
      });
    }
    if(getStorage("panier").length > 0){
      $(".panierBouton").text("Panier (" +  getStorage("panier").length + ")");
    }
    else{
      $(".panierBouton").text("Panier");
    }
  }
  
  function deconnexion(){
    localStorage.setItem('connected', false);
    localStorage.removeItem('adress');
    localStorage.removeItem('coordonne'); 
    update();
  }

  function modal(){ //Modal de connexion
    $("#connexionButton").click(function(){
      $("#myModal").css("display", "block");
    });
  
    $(".close").click(function() {
      $("#myModal").css("display", "none");
    });
  
    $(window).click(function(event) {
      if (event.target == $("#myModal")[0]) {
        $("#myModal").css("display", "none");
      }
    });
  }
  


