class accessoires{
    constructor(titre, texte, image){
        this.titre = titre;
        this.texte = texte;
        this.image = image;
    }
}


fetch("accessoires.json")
.then(function(response) {
  return response.json();
})
.then(function(json){
    let array = new Array;
    let template = document.querySelector('#accessoires');

    for(p of json){
        array.push(Object.assign(new Produit(), p));
    }

    for(const p of array){
        let clone = document.importNode(template.content, true);

        newContent = clone.firstElementChild.innerHTML
            .replace(/{{titre}}/g, p.titre)
            .replace(/{{texte}}/g, p.texte)
            .replace(/{{image}}/g, p.image)
    
        clone.firstElementChild.innerHTML = newContent;
        

        document.querySelector(".grid-container").append(clone);
}
});