[
    {
    nom : "Dupont",
        prenom : "Jean",
        age : 52
    },

    {
        nom : "Durand",
        prenom : "Georges",
        age : 78
    },

    {
        nom : "Martin",
        prenom : "Bruno",
        age : 35
    }
]




function afficherPersonnes() {

    fetch('personnes.json')
        .then(function(response) {
        return response.json(); 
        })

    .then(function(json) {
        const objectURL = URL.createObjectURL(myBlob);
        myImage.src = objectURL;
        });




    let template = document.getElementById("myTemplate");

    for (const p of personnes) { 
        let clone = document.importNode(template.content, true); 

        newContent = clone.innerHTML 
            .replace(/{{nom}}/g, p.nom) 
            .replace(/{{prenom}}/g, p.prenom) 
            .replace(/{{age}}/g, p.age)

    clone.innerHTML = newContent;

    document.body.appendChild(clone);
}
}