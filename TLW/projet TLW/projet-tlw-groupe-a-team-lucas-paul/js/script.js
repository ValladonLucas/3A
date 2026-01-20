//////////////////// NAVBAR //////////////////////

function openNav() {
  document.getElementById("mySidenav").style.width = "250px";
  document.body.style.marginLeft = "250px";
}
  
function closeNav() {
  document.getElementById("mySidenav").style.width = "0";
  document.body.style.marginLeft= "0";
}

////////////////////////////////////////////////////

function openJSONArray(path, objet, callBack, value){
  var array = [];
  fetch(path)
    .then(function(response){
      return response.json();
    })
    .then(function(json){
      for(let i of json){
        array.push(Object.assign(new objet, i));
      }
      callBack(array, value);
    });
}


/////////////// SCROLL BUTTON //////////////////

$(window).scroll(function () { 
  if ($(this).scrollTop() > 200 ) {
      $('#scrollUp').show();
  } else { 
      $('#scrollUp').hide();
  }
})

/////////////// Connexion + Element Permanent ///////////////////////

$(document).ready(function(){
  $(".navBarHolder").load("navBar.html", function(){
    update();
    modal();
  });
  $(".FooterHolder").load("footer.html");
  document.addEventListener('keydown', function(event){
    if(event.key == "Enter"){
      event.preventDefault();
      searchBar($("#searchBarAcceuil").val());
    }
  });
})

//////////////////////////////////////////////////

function getStorage(object){
  var temp = JSON.parse(localStorage.getItem(object));
  if(temp == null){
      return new Array();
  }
  else{
      return temp;
  }
}

///////////////////////////////////////////////////

function searchBar(value){
  if(window.location.href.search("index.html") == -1){
    window.location.href = "index.html";
  }
  openJSONArray("../json/produits.json", Produit, searchInArray, value);
}

function searchInArray(array, value){ 
  searchResult = [];
  for(const p of array){
    if(p.name.toLowerCase().search(value.toLowerCase()) > -1){
      searchResult.push(p);
    }
  }
  document.querySelector('#titreProduitsAccueil').scrollIntoView({ behavior: 'smooth'});
  templateAcceuil(searchResult);
}

function templateAcceuil(array, value){
  document.querySelector(".ProduitsAccueil").innerHTML = "";
  let template = document.querySelector('#product');

  for(const p of array){
      let clone = document.importNode(template.content, true);

      newContent = clone.firstElementChild.innerHTML
          .replace(/{{produit}}/g, p.name)
          .replace(/{{prix}}/g, p.price)
          .replace(/{{image}}/g, p.image)
          .replace(/{id}/g, p.id);
  
      clone.firstElementChild.innerHTML = newContent;
      

      document.querySelector(".ProduitsAccueil").append(clone);
   }
}

////////////////////////////////////////////////




  