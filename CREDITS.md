# Mitwirkende und Quellen

Geschichte, Idee und Klepi: Florian Rasche. Alle Figuren und Ereignisse sind erfunden.

## Mitgelieferte fremde Bestandteile

| Was | Lizenz | Wo |
|---|---|---|
| Three.js r188 (mit GLTFLoader, SkeletonUtils) | MIT | `vendor/three/`, Lizenztext liegt dort |
| Schrift Merriweather | SIL Open Font License 1.1 | `assets/fonts/` |
| Schrift Rubik | SIL Open Font License 1.1 | `assets/fonts/` |

## Womit die Medien entstanden sind

Bis auf die 3D-Personen wurde alles lokal gerechnet. Nichts davon lädt das Spiel von fremden Servern nach.

| Medium | Werkzeug |
|---|---|
| Stimmen | Qwen3-TTS (VoiceDesign für die Vorlagen, Base als Stimmklon). Keine Stimme gehört einem echten Menschen |
| Porträts, Figuren, Standbilder, Hinweisbilder | Qwen-Image 2.1 in ComfyUI. Keine echten Personen als Vorlage |
| 3D-Personen | Meshy (Cloud), aus den eigenen Figurenbildern |
| Clips | MiniMax H3 in ComfyUI |
| Musik | ACE Music V1 Flash in ComfyUI |
| Kulisse und Geräusche | berechnet mit `tools/toene.py` |
| Oberflächen der Räume | Krea 2 Turbo in ComfyUI |
| Räume, Lichtkarten, Klepi | Blender 5.1, eigene Skripte in `tools/blender/` |

Stimmen, Bilder, Clips, Musik, Oberflächen und 3D-Personen sind mit KI erzeugt.
