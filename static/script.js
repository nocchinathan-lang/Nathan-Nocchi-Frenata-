// script.js - manda i dati dell'auto al server e scrive lo spazio di frenata stimato
const modulo = document.getElementById("modulo");
const risultato = document.getElementById("risultato");

modulo.addEventListener("submit", async function (evento) {
  evento.preventDefault(); // la pagina non si ricarica

  // 1. raccogliamo i dati, con i nomi dei campi della classe Auto
  const auto = {
    velocita_kmh: Number(document.getElementById("velocita_kmh").value),
    peso_kg: Number(document.getElementById("peso_kg").value),
    eta_pneumatici_anni: Number(document.getElementById("eta_pneumatici_anni").value)
  };

  // 2. li mandiamo al server
  const risposta = await fetch("/previsione", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(auto)
  });

  // 3. leggiamo la risposta e la scriviamo nella pagina
  const dati = await risposta.json();
  risultato.textContent = "Spazio di frenata stimato: " + dati.spazio_frenata_m + " m";
});
