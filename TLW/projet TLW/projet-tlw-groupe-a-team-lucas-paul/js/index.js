openJSONArray("../json/produits.json", Produit, templateAcceuil, null); //Template de l'acceuil avec tous les produits


////////////////////////////////////////////////////////////////

function Trier(Dec) { //Tri
  document.querySelector(".ProduitsAccueil").innerHTML = "";

  fetch("../json/produits.json")
  .then(function(response) {
    return response.json();
  })
  .then(function(json){
      let array = new Array;
      let template = document.querySelector('#product');
      

      for(const p of json){
          array.push(Object.assign(new Produit(), p));
      }

      if (Dec == true) {
        array.sort((a,b) => b.price - a.price);
      }

      else {array.sort((a,b) => a.price - b.price);
      }


      for(const p of array){
          let clone = document.importNode(template.content, true);

          newContent = clone.firstElementChild.innerHTML
              .replace(/{{produit}}/g, p.name)
              .replace(/{{prix}}/g, p.price)
              .replace(/{{image}}/g, p.image)
              .replace(/{{id}}/g, p.id);
      
          clone.firstElementChild.innerHTML = newContent;
          

          document.querySelector(".ProduitsAccueil").append(clone);
      }
  });

}

function Filtre(Type) {
  document.querySelector(".ProduitsAccueil").innerHTML = "";

  fetch("../json/produits.json")
  .then(function(response) {
    return response.json();
  })
  .then(function(json){
      let array = new Array;
      let template = document.querySelector('#product');

      if (Type == "Mer") {
        array.push(Object.assign(new Produit(), json[1]));
        array.push(Object.assign(new Produit(), json[2]));
        array.push(Object.assign(new Produit(), json[7]));

        for(const p of array){
          let clone = document.importNode(template.content, true);

          newContent = clone.firstElementChild.innerHTML
              .replace(/{{produit}}/g, p.name)
              .replace(/{{prix}}/g, p.price)
              .replace(/{{image}}/g, p.image)
              .replace(/{{id}}/g, p.id);
      
          clone.firstElementChild.innerHTML = newContent;
          

          document.querySelector(".ProduitsAccueil").append(clone);
      }
    };
  

      if (Type == "Foret") {
        array.push(Object.assign(new Produit(), json[4]));
        array.push(Object.assign(new Produit(), json[6]));
        array.push(Object.assign(new Produit(), json[8]));

        for(const p of array){
          let clone = document.importNode(template.content, true);

          newContent = clone.firstElementChild.innerHTML
              .replace(/{{produit}}/g, p.name)
              .replace(/{{prix}}/g, p.price)
              .replace(/{{image}}/g, p.image)
              .replace(/{{id}}/g, p.id);
      
          clone.firstElementChild.innerHTML = newContent;
          

          document.querySelector(".ProduitsAccueil").append(clone);
        }
      };

      if (Type == "Savane") {
        array.push(Object.assign(new Produit(), json[0]));
        array.push(Object.assign(new Produit(), json[11]));
        array.push(Object.assign(new Produit(), json[9]));

        for(const p of array){
          let clone = document.importNode(template.content, true);

          newContent = clone.firstElementChild.innerHTML
              .replace(/{{produit}}/g, p.name)
              .replace(/{{prix}}/g, p.price)
              .replace(/{{image}}/g, p.image)
              .replace(/{{id}}/g, p.id);

          clone.firstElementChild.innerHTML = newContent;
          

          document.querySelector(".ProduitsAccueil").append(clone);
        }
      };

      if (Type == "Fantastique") {
        array.push(Object.assign(new Produit(), json[10]));
        array.push(Object.assign(new Produit(), json[5]));
        array.push(Object.assign(new Produit(), json[3]));

        for(const p of array){
          let clone = document.importNode(template.content, true);

          newContent = clone.firstElementChild.innerHTML
              .replace(/{{produit}}/g, p.name)
              .replace(/{{prix}}/g, p.price)
              .replace(/{{image}}/g, p.image)
              .replace(/{{id}}/g, p.id);

          clone.firstElementChild.innerHTML = newContent;
          

          document.querySelector(".ProduitsAccueil").append(clone);
        }
      };
    }
   )};


/////////////////////// Slide show  /////////////////////////

var slideIndex = 1;
showSlides(slideIndex);

function plusSlides(n) {
  showSlides(slideIndex += n);
}

function currentSlide(n) {
  showSlides(slideIndex = n);
}

function showSlides(n) {
  var i;
  var slides = document.getElementsByClassName("mySlides");
  var dots = document.getElementsByClassName("dot");
  if (n > slides.length) {slideIndex = 1}    
  if (n < 1) {slideIndex = slides.length}

  for (i = 0; i < slides.length; i++) {
      slides[i].style.display = "none";  
  }
  for (i = 0; i < dots.length; i++) {
      dots[i].className = dots[i].className.replace(" active", "");
  }
  slides[slideIndex-1].style.display = "block";  
  dots[slideIndex-1].className += " active";
}

/////////////////// Redirection sur la page de personnalisatio /////////////////

function voirArticle(id){
    window.location.assign("personnalisation.html?id="+id);
}

/////////////////////////////////////

