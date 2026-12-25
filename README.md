# Track Attendance (Demo)
 
O aplicație care îți permite să îți monitorizezi activitățile de zi cu zi.
 
> **Notă:** aceasta este o versiune demo. Deocamdată înregistrează o singură activitate, **prezența la sală**. Voi adăuga și alte activități.


<img width="1920" height="1026" alt="ScreeenshotTracker" src="https://github.com/user-attachments/assets/2b1821ad-f83a-4981-9144-ac25df066a95" />

 
## Funcționalități
 
- Alegerea unei date din calendar (ziua curentă sau una anterioară) și salvarea prezenței
- Afișarea istoricului prezențelor
- Grafic cu numărul de prezențe pe lună
 
## Cerințe
 
- Python 3.12 sau mai nou
- Git
 
## Instalare
 
### 1. Clonează repository-ul
 
```bash
git clone git@github.com:A1exBobo/Track-Attendance-Demo.git
cd Track-Attendance-Demo
```
 
### 2. Creează un mediu virtual Python
 
Trebuie să îți creezi propriul mediu virtual („cutie virtuală”) înainte de a instala dependențele.
 
**Windows (PowerShell):**
 
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```
 
**Linux / macOS:**
 
```bash
python3 -m venv venv
source venv/bin/activate
```
 
### 3. Instalează dependențele
 
Dependențele sunt listate în fișierul `requirments.txt`:
 
```bash
pip install -r requirments.txt
```

 
### 4. Pornește aplicația
 
```bash
python program.py
```
 
## Baza de date
 
Aplicația folosește SQLite. Fișierul `Backend/Data/Database.sqlite` și tabelul necesar **se creează automat** la prima pornire.
 
 
 
