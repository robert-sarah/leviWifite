#!/bin/bash

# WiFiHack v3.0 - Script de lancement
echo "🔧 WiFiHack v3.0 - Outil de hacking WiFi ultra-avancé"
echo ""

# Vérifier les privilèges root
if [ "$EUID" -ne 0 ]; then
    echo "❌ Ce script nécessite les privilèges root"
    echo "💡 Utilisez: sudo ./run.sh"
    exit 1
fi

# Vérifier les dépendances
echo "🔍 Vérification des dépendances..."
required_tools=("aircrack-ng" "airodump-ng" "aireplay-ng")
missing_tools=()

for tool in "${required_tools[@]}"; do
    if ! command -v "$tool" &> /dev/null; then
        missing_tools+=("$tool")
    fi
done

if [ ${#missing_tools[@]} -ne 0 ]; then
    echo "❌ Outils manquants: ${missing_tools[*]}"
    echo "💡 Installez aircrack-ng: sudo apt install aircrack-ng"
    exit 1
fi

echo "✅ Toutes les dépendances sont installées"
echo ""

# Lancer l'application
echo "🚀 Lancement de WiFiHack..."
python3 wifihack.py "$@"
