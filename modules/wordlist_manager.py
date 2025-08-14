#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module de gestion des wordlists
"""

import os
import gzip
import shutil
import requests
from itertools import product
from colorama import Fore, Style

class WordlistManager:
    """Gestionnaire de wordlists avancé"""
    
    def __init__(self):
        self.wordlist_dir = "/usr/share/wordlists"
        self.custom_dir = "./wordlists"
        
        # Créer le répertoire personnalisé s'il n'existe pas
        if not os.path.exists(self.custom_dir):
            os.makedirs(self.custom_dir)
    
    def get_available_wordlists(self):
        """Obtenir toutes les wordlists disponibles"""
        wordlists = []
        
        # Wordlists système
        if os.path.exists(self.wordlist_dir):
            for root, dirs, files in os.walk(self.wordlist_dir):
                for file in files:
                    if file.endswith(('.txt', '.gz')):
                        wordlists.append(os.path.join(root, file))
        
        # Wordlists personnalisées
        if os.path.exists(self.custom_dir):
            for file in os.listdir(self.custom_dir):
                if file.endswith('.txt'):
                    wordlists.append(os.path.join(self.custom_dir, file))
        
        return wordlists
    
    def list_wordlists(self):
        """Lister toutes les wordlists avec leurs informations"""
        wordlists = self.get_available_wordlists()
        
        if not wordlists:
            print("❌ Aucune wordlist trouvée")
            return
        
        print("\n📚 Wordlists disponibles:")
        print("-" * 80)
        print(f"{'N°':<4} {'Nom':<40} {'Taille':<12} {'Type':<10}")
        print("-" * 80)
        
        for i, wordlist in enumerate(wordlists, 1):
            name = os.path.basename(wordlist)
            if len(name) > 38:
                name = name[:35] + "..."
            
            size = self.get_file_size(wordlist)
            wordlist_type = "Système" if self.wordlist_dir in wordlist else "Personnalisée"
            
            print(f"{i:<4} {name:<40} {size:<12} {wordlist_type:<10}")
        
        print("-" * 80)
        print(f"Total: {len(wordlists)} wordlists\n")
    
    def get_file_size(self, filepath):
        """Obtenir la taille d'un fichier"""
        try:
            size = os.path.getsize(filepath)
            if size < 1024:
                return f"{size} B"
            elif size < 1024 * 1024:
                return f"{size/1024:.1f} KB"
            elif size < 1024 * 1024 * 1024:
                return f"{size/(1024*1024):.1f} MB"
            else:
                return f"{size/(1024*1024*1024):.1f} GB"
        except:
            return "N/A"
    
    def create_custom_wordlist(self, filename, words):
        """Créer une wordlist personnalisée"""
        filepath = os.path.join(self.custom_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                for word in words:
                    f.write(word + '\n')
            
            print(f"✅ Wordlist créée: {filepath}")
            return filepath
            
        except Exception as e:
            print(f"❌ Erreur lors de la création de la wordlist: {e}")
            return None
    
    def generate_wordlist(self, filename, charset, min_length, max_length):
        """Générer une wordlist par force brute"""
        print(f"🔧 Génération de wordlist: {charset} ({min_length}-{max_length} caractères)")
        
        filepath = os.path.join(self.custom_dir, filename)
        total_combinations = sum(len(charset) ** i for i in range(min_length, max_length + 1))
        
        print(f"📊 Total de combinaisons: {total_combinations:,}")
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                current = 0
                for length in range(min_length, max_length + 1):
                    print(f"🔄 Génération des mots de {length} caractères...")
                    
                    for combo in product(charset, repeat=length):
                        word = ''.join(combo)
                        f.write(word + '\n')
                        
                        current += 1
                        if current % 10000 == 0:
                            progress = (current / total_combinations) * 100
                            print(f"📈 Progression: {progress:.1f}% ({current:,}/{total_combinations:,})")
            
            print(f"✅ Wordlist générée: {filepath}")
            return filepath
            
        except Exception as e:
            print(f"❌ Erreur lors de la génération: {e}")
            return None
    
    def generate_smart_wordlist(self, filename, base_words, variations=True):
        """Générer une wordlist intelligente avec variations"""
        print(f"🧠 Génération de wordlist intelligente...")
        
        filepath = os.path.join(self.custom_dir, filename)
        all_words = set()
        
        try:
            for word in base_words:
                all_words.add(word)
                
                if variations:
                    # Variations de casse
                    all_words.add(word.lower())
                    all_words.add(word.upper())
                    all_words.add(word.capitalize())
                    
                    # Variations avec chiffres
                    for i in range(10):
                        all_words.add(word + str(i))
                        all_words.add(str(i) + word)
                    
                    # Variations avec années
                    for year in range(1990, 2025):
                        all_words.add(word + str(year))
                        all_words.add(str(year) + word)
                    
                    # Variations avec caractères spéciaux
                    special_chars = ['!', '@', '#', '$', '%', '&', '*']
                    for char in special_chars:
                        all_words.add(word + char)
                        all_words.add(char + word)
                    
                    # L33t speak
                    leet_map = {'a': '4', 'e': '3', 'i': '1', 'o': '0', 's': '5', 't': '7'}
                    leet_word = word
                    for char, replacement in leet_map.items():
                        leet_word = leet_word.replace(char, replacement)
                    all_words.add(leet_word)
            
            # Écrire la wordlist
            with open(filepath, 'w', encoding='utf-8') as f:
                for word in sorted(all_words):
                    f.write(word + '\n')
            
            print(f"✅ Wordlist intelligente générée: {filepath} ({len(all_words)} mots)")
            return filepath
            
        except Exception as e:
            print(f"❌ Erreur lors de la génération intelligente: {e}")
            return None
    
    def download_wordlist(self, url, filename):
        """Télécharger une wordlist depuis une URL"""
        print(f"📥 Téléchargement de {url}...")
        
        filepath = os.path.join(self.custom_dir, filename)
        
        try:
            response = requests.get(url, stream=True)
            response.raise_for_status()
            
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            print(f"✅ Wordlist téléchargée: {filepath}")
            return filepath
            
        except Exception as e:
            print(f"❌ Erreur lors du téléchargement: {e}")
            return None
    
    def extract_gzip(self, gzip_file, output_file):
        """Extraire un fichier gzip"""
        print(f"📦 Extraction de {gzip_file}...")
        
        try:
            with gzip.open(gzip_file, 'rt', encoding='utf-8', errors='ignore') as f_in:
                with open(output_file, 'w', encoding='utf-8') as f_out:
                    shutil.copyfileobj(f_in, f_out)
            
            print(f"✅ Fichier extrait: {output_file}")
            return output_file
            
        except Exception as e:
            print(f"❌ Erreur lors de l'extraction: {e}")
            return None
    
    def merge_wordlists(self, wordlists, output_file):
        """Fusionner plusieurs wordlists"""
        print(f"🔗 Fusion de {len(wordlists)} wordlists...")
        
        filepath = os.path.join(self.custom_dir, output_file)
        all_words = set()
        
        try:
            for wordlist in wordlists:
                if os.path.exists(wordlist):
                    print(f"📖 Lecture de {wordlist}...")
                    with open(wordlist, 'r', encoding='utf-8', errors='ignore') as f:
                        for line in f:
                            word = line.strip()
                            if word:
                                all_words.add(word)
            
            # Écrire la wordlist fusionnée
            with open(filepath, 'w', encoding='utf-8') as f:
                for word in sorted(all_words):
                    f.write(word + '\n')
            
            print(f"✅ Wordlists fusionnées: {filepath} ({len(all_words)} mots uniques)")
            return filepath
            
        except Exception as e:
            print(f"❌ Erreur lors de la fusion: {e}")
            return None
    
    def filter_wordlist(self, input_file, output_file, min_length=4, max_length=20):
        """Filtrer une wordlist selon la longueur"""
        print(f"🔍 Filtrage de {input_file}...")
        
        input_path = input_file if os.path.isabs(input_file) else os.path.join(self.custom_dir, input_file)
        output_path = os.path.join(self.custom_dir, output_file)
        
        try:
            filtered_words = []
            
            with open(input_path, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    word = line.strip()
                    if min_length <= len(word) <= max_length:
                        filtered_words.append(word)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                for word in filtered_words:
                    f.write(word + '\n')
            
            print(f"✅ Wordlist filtrée: {output_path} ({len(filtered_words)} mots)")
            return output_path
            
        except Exception as e:
            print(f"❌ Erreur lors du filtrage: {e}")
            return None
    
    def get_wordlist_stats(self, wordlist_path):
        """Obtenir les statistiques d'une wordlist"""
        try:
            total_words = 0
            min_length = float('inf')
            max_length = 0
            length_distribution = {}
            
            with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    word = line.strip()
                    if word:
                        total_words += 1
                        length = len(word)
                        min_length = min(min_length, length)
                        max_length = max(max_length, length)
                        
                        if length in length_distribution:
                            length_distribution[length] += 1
                        else:
                            length_distribution[length] = 1
            
            print(f"\n📊 Statistiques de {os.path.basename(wordlist_path)}:")
            print(f"   Total de mots: {total_words:,}")
            print(f"   Longueur min: {min_length}")
            print(f"   Longueur max: {max_length}")
            print(f"   Taille du fichier: {self.get_file_size(wordlist_path)}")
            
            if length_distribution:
                print(f"\n   Distribution par longueur:")
                for length in sorted(length_distribution.keys()):
                    count = length_distribution[length]
                    percentage = (count / total_words) * 100
                    print(f"     {length} caractères: {count:,} mots ({percentage:.1f}%)")
            
        except Exception as e:
            print(f"❌ Erreur lors de l'analyse: {e}")
    
    def delete_wordlist(self, wordlist_path):
        """Supprimer une wordlist"""
        try:
            if os.path.exists(wordlist_path):
                os.remove(wordlist_path)
                print(f"✅ Wordlist supprimée: {wordlist_path}")
                return True
            else:
                print(f"❌ Fichier non trouvé: {wordlist_path}")
                return False
        except Exception as e:
            print(f"❌ Erreur lors de la suppression: {e}")
            return False

    def show_menu(self):
        """Afficher le menu de gestion des wordlists"""
        menu = f"""
{Fore.GREEN}📚 GESTION DES WORDLISTS{Style.RESET_ALL}
{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}

{Fore.YELLOW}1.{Style.RESET_ALL} 📋 Lister les wordlists
{Fore.YELLOW}2.{Style.RESET_ALL} 🔧 Générer une wordlist
{Fore.YELLOW}3.{Style.RESET_ALL} 🧠 Générer une wordlist intelligente
{Fore.YELLOW}4.{Style.RESET_ALL} 📥 Télécharger une wordlist
{Fore.YELLOW}5.{Style.RESET_ALL} 📦 Extraire un fichier gzip
{Fore.YELLOW}6.{Style.RESET_ALL} 🔗 Fusionner des wordlists
{Fore.YELLOW}7.{Style.RESET_ALL} 🔍 Filtrer une wordlist
{Fore.YELLOW}8.{Style.RESET_ALL} 📊 Analyser une wordlist
{Fore.YELLOW}9.{Style.RESET_ALL} 🗑️ Supprimer une wordlist
{Fore.YELLOW}0.{Style.RESET_ALL} 🔙 Retour

{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}
"""
        print(menu)
