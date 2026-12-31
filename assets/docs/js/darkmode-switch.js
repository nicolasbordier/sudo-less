// sudo-less : remplace le script du thème. Bouton clair/sombre de l'en-tête : le choix est conservé
// dans le navigateur du visiteur. La page ne suit plus les changements de réglage du système, qui
// écrasaient ce choix
const mode = document.getElementById('mode');

if (mode) {
    mode.addEventListener('click', () => {
        const sombre = document.documentElement.toggleAttribute('data-dark-mode');
        try {
            localStorage.setItem('theme', sombre ? 'dark' : 'light');
        } catch {
            // Stockage local refusé : le choix vaut pour cette page seulement
        }
    });
}

// Impression : toujours en clair. Sans les fonds, que les navigateurs n'impriment pas, le texte du mode
// sombre sortirait en gris pâle sur le papier
let retablir = false;

window.addEventListener('beforeprint', () => {
    retablir = document.documentElement.hasAttribute('data-dark-mode');
    document.documentElement.removeAttribute('data-dark-mode');
});

window.addEventListener('afterprint', () => {
    if (retablir) document.documentElement.setAttribute('data-dark-mode', '');
});
