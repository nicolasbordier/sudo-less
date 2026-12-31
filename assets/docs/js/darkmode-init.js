// sudo-less : remplace le script du thème. Le mode sombre est celui par défaut, quel que soit le
// réglage du système : l'attribut data-dark-mode est écrit dans le HTML (layouts/docs/baseof.html) et
// s'applique donc aussi sans JavaScript. Ce script, exécuté avant l'affichage, ne le retire que si le
// visiteur a choisi le mode clair avec le bouton de l'en-tête (darkmode-switch.js)
try {
    if (localStorage.getItem('theme') === 'light') {
        document.documentElement.removeAttribute('data-dark-mode');
    }
} catch {
    // Stockage local refusé par le navigateur : le mode par défaut reste affiché
}
