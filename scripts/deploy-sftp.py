"""Publie le site généré sur l'hébergement OVH, en SFTP.

Usage : SFTP_HOST=… SFTP_USER=… SSHPASS=… python3 scripts/deploy-sftp.py public

N'envoie que les fichiers nouveaux ou modifiés : la liste des fichiers en ligne et leur
empreinte sont gardées sur le serveur, à côté du dossier www (donc hors du site). Les fichiers
retirés du site sont supprimés du serveur, mais jamais ceux que ce script n'a pas envoyés.
La liste est mise à jour en dernier : un envoi interrompu est repris à la publication suivante.

L'identité du serveur doit figurer dans ~/.ssh/known_hosts, sinon la connexion est refusée.
Le mot de passe est lu par sshpass dans la variable d'environnement SSHPASS.

Dépendances : sftp (OpenSSH) et sshpass.
"""
import concurrent.futures
import hashlib
import json
import os
import posixpath
import subprocess
import sys
import tempfile

REMOTE_ROOT = "www"
MANIFEST = "sudo-less-manifest.json"
# Offre gratuite : 100 Mo ; la marge laisse la place aux fichiers envoyés avant les suppressions
MAX_BYTES = 90_000_000
CONNECTIONS = 4


def sftp(commands):
    """Exécute des commandes sftp ; une commande précédée de « - » peut échouer."""
    if not commands:
        return
    target = f"{os.environ['SFTP_USER']}@{os.environ['SFTP_HOST']}"
    result = subprocess.run(
        ["sshpass", "-e", "sftp", "-oLogLevel=ERROR", "-oBatchMode=no", "-oStrictHostKeyChecking=yes",
         "-oPreferredAuthentications=password", "-oNumberOfPasswordPrompts=1",
         "-oConnectTimeout=20", "-oServerAliveInterval=15", "-b", "-", target],
        input="\n".join(commands) + "\n", text=True, capture_output=True)
    if result.returncode:
        sys.exit(f"Échec SFTP (code {result.returncode}) :\n{result.stderr.strip()[-2000:]}")


def local_files(root):
    files = {}
    for folder, _, names in os.walk(root):
        for name in names:
            path = os.path.join(folder, name)
            with open(path, "rb") as f:
                files[os.path.relpath(path, root).replace(os.sep, "/")] = hashlib.sha256(f.read()).hexdigest()
    return files


def parents(paths):
    folders = set()
    for path in paths:
        while path := posixpath.dirname(path):
            folders.add(path)
    return folders


def online_files(folder):
    path = os.path.join(folder, "online.json")
    sftp([f'-get "{MANIFEST}" "{path}"'])
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def upload(source, target):
    """Envoie sous un nom provisoire puis renomme : un visiteur ne reçoit jamais un fichier à
    moitié écrit, et la page d'attente d'OVH est remplacée (écrire directement dans ce
    www/index.html échoue : « No such file or directory », sans doute un lien symbolique)."""
    return [f'put "{source}" "{target}.envoi"', f'rename "{target}.envoi" "{target}"']


def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "public")
    files = local_files(root)
    size = sum(os.path.getsize(os.path.join(root, path)) for path in files)
    if "index.html" not in files:
        sys.exit(f"{root} ne contient pas de site généré")
    if size > MAX_BYTES:
        sys.exit(f"Le site pèse {size / 1e6:.1f} Mo, plus que les {MAX_BYTES / 1e6:.0f} Mo prévus")

    with tempfile.TemporaryDirectory() as folder:
        online = online_files(folder)
        changed = sorted(path for path in files if files[path] != online.get(path))
        removed = sorted(path for path in online if path not in files)
        print(f"{len(files)} fichiers, {size / 1e6:.1f} Mo : {len(changed)} à envoyer, {len(removed)} à supprimer",
              flush=True)
        if not changed and not removed:
            return

        sftp([f'-mkdir "{REMOTE_ROOT}/{path}"' for path in sorted(parents(files) - parents(online))])
        # Les pages partent après les fichiers qu'elles utilisent
        pages = [path for path in changed if path.endswith(".html")]
        others = [path for path in changed if not path.endswith(".html")]
        with concurrent.futures.ThreadPoolExecutor(CONNECTIONS) as pool:
            for group in (others, pages):
                list(pool.map(sftp, (
                    [command for path in group[i::CONNECTIONS]
                     for command in upload(os.path.join(root, path), f"{REMOTE_ROOT}/{path}")]
                    for i in range(CONNECTIONS))))
        sftp([f'-rm "{REMOTE_ROOT}/{path}"' for path in removed]
             + [f'-rmdir "{REMOTE_ROOT}/{path}"' for path in sorted(parents(online) - parents(files), reverse=True)])

        manifest = os.path.join(folder, "manifest.json")
        with open(manifest, "w", encoding="utf-8") as f:
            json.dump(files, f, indent=0, sort_keys=True)
        sftp(upload(manifest, MANIFEST))
    print("Site publié")


if __name__ == "__main__":
    main()
