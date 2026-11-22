iAtlas – strona iatlas.pl (PL + EN)

1. Otwórz config.py i uzupełnij: OPERATOR_NAME, OPERATOR_ADDRESS, CONTACT_EMAIL (NIP jeśli masz firmę).
2. Uruchom:  python3 build.py   (powstanie folder dist/)
3. Wgraj CAŁĄ ZAWARTOŚĆ folderu dist/ do katalogu głównego domeny na home.pl (WebFTP),
   razem z plikiem .htaccess i folderem .well-known. Stary index.html zostanie nadpisany.
4. Gdy aplikacja będzie gotowa: wpisz APP_URL / APP_STORE_URL / PLAY_STORE_URL w config.py,
   uruchom build.py i wgraj ponownie - pojawią się przyciski "Zaloguj się" / "Zarejestruj się" i sklepy.
