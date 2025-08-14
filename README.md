# WiFiHack v3.0 - Outil de Hacking WiFi Ultra-Avancé

## 🚀 Description

WiFiHack v3.0 est un outil de hacking WiFi ultra-avancé, plus puissant que Wifite, avec automatisation complète et fonctionnalités avancées. Il combine la simplicité d'utilisation de Wifite avec des capacités d'attaque et d'analyse sophistiquées.

## ✨ Fonctionnalités Principales

### 🔍 Scan Avancé
- **Détection automatique d'interfaces** WiFi
- **Scan basique et avancé** des réseaux
- **Analyse de vulnérabilités** intégrée
- **Détection de fabricants** (OUI)
- **Analyse de puissance de signal**
- **Export des résultats** en JSON

### ⚔️ Attaques WiFi
- **Attaque de déauthentification**
- **Attaque d'authentification factice**
- **Attaque ARP replay**
- **Attaque ChopChop**
- **Attaque de fragmentation**
- **Attaque interactive**
- **Capture de paquets**

### 🔓 Cracking Multi-Méthodes
- **Cracking WEP** automatique
- **Cracking WPA/WPA2** avec wordlists
- **Attaque WPS** (Reaver)
- **Attaque Pixie Dust**
- **Extraction de handshakes**
- **Conversion de fichiers de capture**

### 🤖 Mode Automatique (Comme Wifite)
- **Attaque automatique** d'un réseau
- **Attaque automatique** de tous les réseaux
- **Sélection intelligente** des méthodes d'attaque
- **Détection automatique** du type de chiffrement
- **Tentatives multiples** avec différentes techniques

### 📚 Gestion Avancée des Wordlists
- **Listage** des wordlists disponibles
- **Génération** de wordlists personnalisées
- **Génération intelligente** avec variations
- **Téléchargement** de wordlists
- **Extraction** de fichiers gzip
- **Fusion** de wordlists
- **Filtrage** par longueur
- **Analyse statistique**
- **Suppression** de wordlists

### 🔧 **Nouvelles Fonctionnalités v3.0**
- **Système de logging** complet avec niveaux configurables
- **Validation robuste** de toutes les entrées utilisateur
- **Barres de progression** et spinners pour une meilleure UX
- **Génération de rapports** en JSON, TXT et HTML
- **Gestionnaire de configuration** interactif
- **Analyse avancée** des réseaux et vulnérabilités
- **Statistiques détaillées** des scans
- **Rapports de sécurité** automatiques
- **Interface utilisateur** améliorée avec statut en temps réel

## 🛠️ Installation

### Prérequis
- Python 3.7+
- Privilèges root
- Suite aircrack-ng

### Installation des dépendances système
```bash
# Installer aircrack-ng
sudo apt update
sudo apt install aircrack-ng

# Ou sur Kali/Parrot
sudo apt install aircrack-ng reaver pixiewps
```

### Installation des dépendances Python
```bash
# Créer un environnement virtuel
python3 -m venv venv
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

## 🚀 Utilisation

### Mode Interactif (Recommandé)
```bash
sudo python3 wifihack.py
```

### Mode Automatique (Comme Wifite)
```bash
sudo python3 wifihack.py --auto
```

### Options en Ligne de Commande
```bash
# Afficher l'aide
python3 wifihack.py --help

# Scanner les réseaux
sudo python3 wifihack.py --scan --duration 60

# Attaquer un réseau spécifique
sudo python3 wifihack.py --attack --target AA:BB:CC:DD:EE:FF

# Spécifier une interface
sudo python3 wifihack.py --interface wlan0 --auto

# Exporter les résultats
sudo python3 wifihack.py --export results.json

# Gérer les wordlists
sudo python3 wifihack.py --wordlist

# Mode automatique complet
sudo python3 wifihack.py --auto --interface wlan0
```

### Script de Lancement
```bash
# Rendre le script exécutable
chmod +x run.sh

# Lancer avec le script
sudo ./run.sh --auto
```

## 📁 Structure du Projet

```
levidescripter/
├── wifihack.py              # Application principale
├── run.sh                   # Script de lancement
├── requirements.txt         # Dépendances Python
├── README.md               # Documentation
└── modules/
    ├── __init__.py
    ├── wifi_scanner.py      # Scanner WiFi basique
    ├── advanced_scanner.py  # Scanner WiFi avancé
    ├── wifi_attacker.py     # Attaques WiFi
    ├── wifi_cracker.py      # Cracking WiFi
    ├── auto_attacker.py     # Attaques automatiques
    ├── wordlist_manager.py  # Gestion des wordlists
    ├── logger.py            # Système de logging
    ├── validator.py         # Validation des entrées
    ├── progress_bar.py      # Barres de progression
    ├── report_generator.py  # Génération de rapports
    └── config_manager.py    # Gestion de configuration
```

## 🎯 Fonctionnalités Avancées

### Mode Automatique Ultra-Puissant
Le mode automatique analyse automatiquement :
- **Type de chiffrement** (WEP, WPA, WPA2, Open)
- **Vulnérabilités** (WPS, IVs élevés, signal fort)
- **Difficulté d'attaque** basée sur la sécurité
- **Méthodes d'attaque** optimales

### Analyse de Vulnérabilités
- **Détection WPS** activé
- **Analyse des IVs** pour WEP
- **Puissance de signal** critique
- **Niveau de trafic** élevé
- **Fabricant** de l'équipement

### Gestion Intelligente des Wordlists
- **Génération intelligente** avec variations (l33t speak, années, caractères spéciaux)
- **Fusion automatique** de plusieurs wordlists
- **Filtrage par longueur** et complexité
- **Statistiques détaillées** (distribution, taille, etc.)

## 🔧 Configuration

### Variables d'Environnement
```bash
# Définir l'interface par défaut
export WIFIHACK_INTERFACE=wlan0

# Définir le répertoire des wordlists
export WIFIHACK_WORDLIST_DIR=/usr/share/wordlists
```

### Fichier de Configuration
```bash
# Créer un fichier de configuration
mkdir -p ~/.config/wifihack
touch ~/.config/wifihack/config.json
```

## 📊 Exemples d'Utilisation

### Scan Rapide
```bash
sudo python3 wifihack.py --scan --duration 30
```

### Attaque Automatique Complète
```bash
sudo python3 wifihack.py --auto
```

### Cracking Ciblé
```bash
sudo python3 wifihack.py --crack --target AA:BB:CC:DD:EE:FF
```

### Gestion des Wordlists
```bash
sudo python3 wifihack.py --wordlist
```

## 🛡️ Sécurité et Éthique

### ⚠️ Avertissements Importants
- **Utilisez cet outil uniquement sur vos propres réseaux**
- **Respectez les lois locales** sur la cybersécurité
- **N'utilisez pas pour des activités malveillantes**
- **Testez uniquement avec autorisation**

### Bonnes Pratiques
- Testez sur des environnements contrôlés
- Documentez vos tests de sécurité
- Respectez les politiques de sécurité
- Utilisez pour l'éducation et la recherche

## 🐛 Dépannage

### Problèmes Courants

#### Erreur de privilèges root
```bash
# Solution
sudo python3 wifihack.py
```

#### Outils manquants
```bash
# Installer aircrack-ng
sudo apt install aircrack-ng

# Installer reaver et pixiewps
sudo apt install reaver pixiewps
```

#### Interface WiFi non détectée
```bash
# Vérifier les interfaces
iwconfig

# Activer l'interface
sudo ifconfig wlan0 up
```

#### Erreurs de dépendances Python
```bash
# Réinstaller les dépendances
pip install --upgrade -r requirements.txt
```

## 📈 Améliorations Futures

- [ ] Interface graphique (GUI)
- [ ] Support des réseaux 5GHz
- [ ] Attaques avancées (KRACK, Dragonblood)
- [ ] Intégration avec d'autres outils
- [ ] Base de données de vulnérabilités
- [ ] Rapports automatisés
- [ ] Support multi-langues

## 🤝 Contribution

Les contributions sont les bienvenues ! Pour contribuer :

1. Fork le projet
2. Créez une branche pour votre fonctionnalité
3. Committez vos changements
4. Poussez vers la branche
5. Ouvrez une Pull Request

## 📄 Licence

Ce projet est fourni à des fins éducatives uniquement. L'utilisateur est responsable de l'utilisation éthique et légale de cet outil.

## ⚖️ Avertissement Légal

**ATTENTION :** Cet outil est destiné uniquement à des fins éducatives et de test de sécurité autorisé. L'utilisation de cet outil pour attaquer des réseaux sans autorisation est illégale et peut entraîner des poursuites judiciaires.

L'auteur n'est pas responsable de l'utilisation malveillante de cet outil. Utilisez-le de manière éthique et responsable.

---

**🔧 WiFiHack v3.0 - Plus puissant que Wifite avec automatisation complète !**
