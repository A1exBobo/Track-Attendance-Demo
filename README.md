Track-Attendance
Descriere

Track-Attendance este o aplicație desktop dezvoltată în Python, destinată monitorizării și evidenței activităților zilnice.

În versiunea actuală, aplicația urmărește exclusiv prezențele la sală (Gym Attendance Tracker), oferind utilizatorilor posibilitatea de a înregistra și monitoriza frecvența antrenamentelor.

Proiectul reprezintă o versiune inițială (demo), urmând ca dezvoltarea să continue prin intermediul unui fork, care va extinde funcționalitățile aplicației pentru a permite monitorizarea mai multor tipuri de activități zilnice, nu doar a celor sportive.

Tehnologii utilizate
Python – limbajul de programare.
Tkinter – pentru dezvoltarea interfeței grafice.
SQLite – pentru stocarea și gestionarea datelor.
Matplotlib – pentru reprezentarea grafică și vizualizarea statisticilor.
Instalare și configurare

Pentru a instala și rula aplicația local, urmați pașii de mai jos.

1. Clonarea repository-ului
bash
git clone <repository-url>
cd Track-Attendance

2. Crearea mediului virtual
bash
python3 -m venv venv

3. Activarea mediului virtual

Pe Linux și macOS:

bash
source venv/bin/activate

4. Instalarea dependențelor
bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

5. Pornirea aplicației
bash
python3 program.py

Baza de date

Aplicația utilizează SQLite pentru stocarea informațiilor privind prezențele la sală.

Locația bazei de date:

text
Backend/Data/Database.sqlite


Dacă baza de date nu există, aceasta va fi creată automat la pornirea aplicației.

Dezvoltări viitoare

Versiunea actuală se concentrează exclusiv pe monitorizarea prezențelor la sală. Într-o etapă ulterioară, proiectul va fi extins prin dezvoltarea unui fork care va transforma aplicația într-un sistem mai complex de monitorizare a activităților zilnice.

Obiectivul este de a permite utilizatorilor să urmărească mai multe categorii de activități, oferind o imagine de ansamblu asupra rutinei și obiceiurilor lor zilnice.  
  
  