#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module de barres de progression pour WiFiHack v3.0
"""

import time
import threading
from colorama import Fore, Style

class ProgressBar:
    """Barre de progression avancée"""
    
    def __init__(self, total=100, width=50, title="Progression"):
        self.total = total
        self.width = width
        self.title = title
        self.current = 0
        self.start_time = time.time()
        self.running = False
        self.lock = threading.Lock()
    
    def start(self):
        """Démarrer la barre de progression"""
        self.running = True
        self.start_time = time.time()
        self.update(0)
    
    def update(self, value):
        """Mettre à jour la progression"""
        with self.lock:
            self.current = min(value, self.total)
            self._display()
    
    def increment(self, value=1):
        """Incrémenter la progression"""
        with self.lock:
            self.current = min(self.current + value, self.total)
            self._display()
    
    def _display(self):
        """Afficher la barre de progression"""
        if not self.running:
            return
        
        percentage = (self.current / self.total) * 100
        filled_width = int(self.width * self.current // self.total)
        
        # Calculer le temps écoulé et estimé
        elapsed_time = time.time() - self.start_time
        if self.current > 0:
            estimated_total = (elapsed_time / self.current) * self.total
            remaining_time = estimated_total - elapsed_time
        else:
            remaining_time = 0
        
        # Créer la barre
        bar = '█' * filled_width + '░' * (self.width - filled_width)
        
        # Couleur basée sur la progression
        if percentage < 30:
            color = Fore.RED
        elif percentage < 70:
            color = Fore.YELLOW
        else:
            color = Fore.GREEN
        
        # Afficher la barre
        print(f"\r{Fore.CYAN}{self.title}:{Style.RESET_ALL} [{color}{bar}{Style.RESET_ALL}] "
              f"{percentage:5.1f}% ({self.current}/{self.total}) "
              f"⏱️ {elapsed_time:.1f}s / ⏳ {remaining_time:.1f}s", end='', flush=True)
        
        if self.current >= self.total:
            print()  # Nouvelle ligne à la fin
    
    def finish(self):
        """Terminer la barre de progression"""
        self.running = False
        self.update(self.total)
        print(f"\n{Fore.GREEN}✅ {self.title} terminé !{Style.RESET_ALL}")
    
    def stop(self):
        """Arrêter la barre de progression"""
        self.running = False
        print()  # Nouvelle ligne

class Spinner:
    """Spinner pour les opérations en cours"""
    
    def __init__(self, message="Chargement..."):
        self.message = message
        self.running = False
        self.spinner_chars = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        self.current_char = 0
    
    def start(self):
        """Démarrer le spinner"""
        self.running = True
        self.spinner_thread = threading.Thread(target=self._spin)
        self.spinner_thread.daemon = True
        self.spinner_thread.start()
    
    def _spin(self):
        """Animation du spinner"""
        while self.running:
            char = self.spinner_chars[self.current_char]
            print(f"\r{Fore.CYAN}{char}{Style.RESET_ALL} {self.message}", end='', flush=True)
            time.sleep(0.1)
            self.current_char = (self.current_char + 1) % len(self.spinner_chars)
    
    def stop(self, success=True):
        """Arrêter le spinner"""
        self.running = False
        if success:
            print(f"\r{Fore.GREEN}✅{Style.RESET_ALL} {self.message} - Terminé")
        else:
            print(f"\r{Fore.RED}❌{Style.RESET_ALL} {self.message} - Échoué")

class StatusDisplay:
    """Affichage de statut en temps réel"""
    
    def __init__(self):
        self.status_lines = {}
        self.lock = threading.Lock()
    
    def update_status(self, key, status, color=Fore.WHITE):
        """Mettre à jour un statut"""
        with self.lock:
            self.status_lines[key] = (status, color)
            self._redraw()
    
    def _redraw(self):
        """Redessiner l'affichage"""
        print("\033[2J\033[H")  # Effacer l'écran
        print(f"{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗{Style.RESET_ALL}")
        print(f"{Fore.CYAN}║                    WiFiHack v3.0 - Statut                    ║{Style.RESET_ALL}")
        print(f"{Fore.CYAN}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        print()
        
        for key, (status, color) in self.status_lines.items():
            print(f"{color}• {key}: {status}{Style.RESET_ALL}")
        
        print()
    
    def clear(self):
        """Effacer tous les statuts"""
        with self.lock:
            self.status_lines.clear()
            print("\033[2J\033[H")  # Effacer l'écran
