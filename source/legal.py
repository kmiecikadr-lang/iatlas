# Teksty prawne (PL / EN). Placeholdery: {OP} {ADDR} {NIP} {MAIL} {DATE}
# To jest solidny projekt, ale NIE jest poradą prawną - przed startem sprzedaży
# powinien go przejrzeć prawnik.

PRIVACY = {
"pl": ("Polityka prywatności", """
<p class="lead">Ostatnia aktualizacja: {DATE}. Dokument dotyczy strony iatlas.pl oraz aplikacji iAtlas. Część dotycząca aplikacji zacznie obowiązywać w dniu jej uruchomienia.</p>

<h2>1. Kto jest administratorem danych</h2>
<p>Administratorem Twoich danych osobowych jest: {OP}, {ADDR}{NIP_PL}. Kontakt w sprawach danych osobowych: {MAIL}.</p>

<h2>2. Jakie dane przetwarzamy i dlaczego</h2>
<table>
<tr><th>Cel</th><th>Dane</th><th>Podstawa prawna (RODO)</th></tr>
<tr><td>Wyświetlenie strony i jej bezpieczeństwo</td><td>adres IP, data i godzina, adres żądanej strony, typ przeglądarki (logi serwera)</td><td>art. 6 ust. 1 lit. f – prawnie uzasadniony interes (zapewnienie bezpieczeństwa i działania strony)</td></tr>
<tr><td>Odpowiedź na wiadomość e-mail</td><td>adres e-mail, treść wiadomości</td><td>art. 6 ust. 1 lit. f – odpowiedź na Twoje zapytanie; art. 6 ust. 1 lit. b, jeśli dotyczy zawarcia umowy</td></tr>
<tr><td>Konto i korzystanie z aplikacji (po uruchomieniu)</td><td>adres e-mail, hasło (przechowywane wyłącznie w postaci zaszyfrowanego skrótu), plan treningowy, wpisy treningowe i biegowe, wyniki</td><td>art. 6 ust. 1 lit. b – wykonanie umowy o świadczenie usługi</td></tr>
<tr><td>Dane o zdrowiu i sylwetce w aplikacji (po uruchomieniu), np. masa ciała, samopoczucie, zdjęcia postępów, informacje o kontuzjach</td><td>dane, które sam podajesz</td><td>art. 9 ust. 2 lit. a – Twoja wyraźna zgoda, którą możesz wycofać w każdej chwili</td></tr>
<tr><td>Płatności (po uruchomieniu sprzedaży)</td><td>dane transakcji; dane karty przetwarza wyłącznie operator płatności</td><td>art. 6 ust. 1 lit. b oraz lit. c – obowiązki podatkowe i księgowe</td></tr>
<tr><td>Dochodzenie lub obrona roszczeń</td><td>dane niezbędne do wykazania zdarzeń</td><td>art. 6 ust. 1 lit. f</td></tr>
</table>
<p>Podanie danych jest dobrowolne, ale niektóre są niezbędne do założenia konta i korzystania z aplikacji. Podanie danych o zdrowiu i zdjęć jest dobrowolne; brak zgody nie może być jedynym powodem odmowy korzystania z podstawowych funkcji dziennika treningowego.</p>

<h2>3. Odbiorcy danych</h2>
<p>Dane mogą być powierzane dostawcom usług, którzy przetwarzają je na nasze zlecenie: dostawcy hostingu strony (home.pl), dostawcy infrastruktury aplikacji i bazy danych (Lovable / Supabase), operatorowi płatności oraz dostawcy poczty e-mail. Aktualną listę podmiotów podamy w aplikacji przed jej uruchomieniem. Dane mogą też być ujawnione organom publicznym, gdy wymaga tego prawo.</p>
<p>Jeśli korzystasz z aplikacji, a Twoim trenerem w iAtlas jest wskazana osoba, trener widzi Twój plan, dziennik i wiadomości w zakresie niezbędnym do prowadzenia treningów. Zakres dostępu do zdjęć i danych o zdrowiu opiszemy w aplikacji przy wyrażaniu zgody.</p>

<h2>4. Przekazywanie danych poza EOG</h2>
<p>Gdy dostawca przetwarza dane poza Europejskim Obszarem Gospodarczym, robimy to tylko na podstawie decyzji stwierdzającej odpowiedni stopień ochrony (np. EU–US Data Privacy Framework) albo standardowych klauzul umownych zatwierdzonych przez Komisję Europejską.</p>

<h2>5. Jak długo przechowujemy dane</h2>
<ul>
<li>logi serwera – do 30 dni, chyba że są potrzebne do wyjaśnienia incydentu bezpieczeństwa;</li>
<li>korespondencję e-mail – do 12 miesięcy od ostatniej wiadomości, a w razie roszczeń do ich przedawnienia;</li>
<li>dane konta i dziennika – do usunięcia konta; po usunięciu kasujemy dane w ciągu 30 dni, z wyjątkiem tych, które musimy zachować z mocy prawa;</li>
<li>dokumenty księgowe – przez okres wymagany przepisami (obecnie 5 lat od końca roku podatkowego).</li>
</ul>

<h2>6. Twoje prawa</h2>
<p>Masz prawo do: dostępu do danych, ich sprostowania, usunięcia, ograniczenia przetwarzania, przenoszenia danych oraz sprzeciwu wobec przetwarzania opartego na prawnie uzasadnionym interesie. Jeśli przetwarzamy dane na podstawie zgody, możesz ją wycofać w każdej chwili – nie wpływa to na zgodność z prawem przetwarzania przed wycofaniem. Aby skorzystać z praw, napisz na {MAIL}. Odpowiemy w ciągu miesiąca.</p>
<p>Masz też prawo wnieść skargę do organu nadzorczego: Prezesa Urzędu Ochrony Danych Osobowych (ul. Stawki 2, 00-193 Warszawa, uodo.gov.pl). Jeśli mieszkasz w innym państwie, możesz złożyć skargę do organu w swoim kraju, a w Wielkiej Brytanii – do Information Commissioner’s Office (ico.org.uk).</p>
<p>Nie podejmujemy wobec Ciebie decyzji opartych wyłącznie na zautomatyzowanym przetwarzaniu, które wywoływałyby skutki prawne.</p>

<h2>7. Cookies i podobne technologie</h2>
<p>Strona iatlas.pl nie używa plików cookies, narzędzi analitycznych ani reklamowych i nie ładuje zasobów z serwerów zewnętrznych (czcionki i grafiki są hostowane u nas). Szczegóły: <a href="{COOKIES_URL}">polityka cookies</a>.</p>

<h2>8. Bezpieczeństwo</h2>
<p>Stosujemy szyfrowane połączenie (HTTPS), szyfrowane przechowywanie haseł, kontrolę dostępu do danych w bazie oraz zasadę minimalnych uprawnień. Żaden system nie jest w pełni bezpieczny; o naruszeniu ochrony danych zawiadomimy Cię i organ nadzorczy w zakresie, w jakim wymaga tego prawo. Lukę bezpieczeństwa możesz zgłosić zgodnie z plikiem <a href="/.well-known/security.txt">security.txt</a>.</p>

<h2>9. Osoby niepełnoletnie</h2>
<p>Aplikacja jest przeznaczona dla osób, które ukończyły 16 lat. Osoby poniżej 16. roku życia mogą z niej korzystać wyłącznie za zgodą opiekuna prawnego.</p>

<h2>10. Zmiany polityki</h2>
<p>O istotnych zmianach poinformujemy na stronie i – jeśli masz konto – w aplikacji lub e-mailem. Aktualna wersja jest zawsze dostępna pod tym adresem.</p>
"""),
"en": ("Privacy Policy", """
<p class="lead">Last updated: {DATE}. This policy covers the iatlas.pl website and the iAtlas app. The app-related parts apply from the day the app launches.</p>

<h2>1. Data controller</h2>
<p>The controller of your personal data is: {OP}, {ADDR}{NIP_EN}. Contact for data protection matters: {MAIL}.</p>

<h2>2. What data we process and why</h2>
<table>
<tr><th>Purpose</th><th>Data</th><th>Legal basis (GDPR / UK GDPR)</th></tr>
<tr><td>Serving the website and keeping it secure</td><td>IP address, date and time, requested page, browser type (server logs)</td><td>Art. 6(1)(f) – legitimate interests (security and operation of the site)</td></tr>
<tr><td>Replying to your email</td><td>email address, message content</td><td>Art. 6(1)(f) – answering your enquiry; Art. 6(1)(b) where it relates to a contract</td></tr>
<tr><td>Account and use of the app (after launch)</td><td>email address, password (stored only as a salted hash), training plan, workout and run entries, results</td><td>Art. 6(1)(b) – performance of the contract</td></tr>
<tr><td>Health and body-related data in the app (after launch), e.g. body weight, wellbeing, progress photos, injury information</td><td>data you choose to enter</td><td>Art. 9(2)(a) – your explicit consent, which you can withdraw at any time</td></tr>
<tr><td>Payments (once sales start)</td><td>transaction data; card details are processed only by the payment provider</td><td>Art. 6(1)(b) and 6(1)(c) – tax and accounting obligations</td></tr>
<tr><td>Establishing or defending legal claims</td><td>data necessary to show relevant events</td><td>Art. 6(1)(f)</td></tr>
</table>
<p>Providing data is voluntary, but some data is needed to create an account and use the app. Providing health data and photos is optional; lack of consent will not on its own be a reason to refuse you the basic training log features.</p>

<h2>3. Recipients</h2>
<p>We may share data with service providers who process it on our behalf: website hosting (home.pl), app infrastructure and database (Lovable / Supabase), a payment provider and an email provider. We will list the current providers in the app before launch. Data may also be disclosed to public authorities where the law requires it.</p>
<p>If you use the app and a trainer is assigned to you in iAtlas, that trainer sees your plan, training log and messages to the extent necessary to coach you. We will describe access to photos and health data in the app when asking for your consent.</p>

<h2>4. Transfers outside the EEA / UK</h2>
<p>If a provider processes data outside the European Economic Area or the UK, we do so only on the basis of an adequacy decision (for example the EU–US Data Privacy Framework) or standard contractual clauses (and the UK addendum where relevant).</p>

<h2>5. Retention</h2>
<ul>
<li>server logs – up to 30 days, unless needed to investigate a security incident;</li>
<li>email correspondence – up to 12 months after the last message, and longer if needed for legal claims until they become time-barred;</li>
<li>account and training log data – until you delete your account; after deletion we erase data within 30 days, except what we must keep by law;</li>
<li>accounting records – for the period required by law (currently 5 years from the end of the tax year in Poland).</li>
</ul>

<h2>6. Your rights</h2>
<p>You have the right to access, rectify and erase your data, restrict processing, data portability, and to object to processing based on legitimate interests. Where processing is based on consent, you can withdraw it at any time without affecting processing carried out before withdrawal. To exercise your rights, email {MAIL}. We will reply within one month.</p>
<p>You may lodge a complaint with a supervisory authority: in Poland, the President of the Personal Data Protection Office (UODO, ul. Stawki 2, 00-193 Warsaw, uodo.gov.pl); in the UK, the Information Commissioner’s Office (ico.org.uk); or the authority in your own country of residence.</p>
<p>We do not make decisions based solely on automated processing that produce legal effects for you.</p>

<h2>7. Cookies and similar technologies</h2>
<p>iatlas.pl does not use cookies, analytics or advertising tools and loads no resources from third-party servers (fonts and graphics are self-hosted). Details: <a href="{COOKIES_URL}">cookie policy</a>.</p>

<h2>8. Security</h2>
<p>We use encrypted connections (HTTPS), hashed password storage, database access controls and the principle of least privilege. No system is perfectly secure; where the law requires, we will notify you and the supervisory authority of a personal data breach. You can report a vulnerability as described in our <a href="/.well-known/security.txt">security.txt</a>.</p>

<h2>9. Minors</h2>
<p>The app is intended for people aged 16 and over. People under 16 may use it only with the consent of a parent or legal guardian.</p>

<h2>10. Changes</h2>
<p>We will announce material changes on the website and, if you have an account, in the app or by email. The current version is always available at this address.</p>
"""),
}

COOKIES = {
"pl": ("Polityka cookies", """
<p class="lead">Ostatnia aktualizacja: {DATE}.</p>
<h2>Strona iatlas.pl</h2>
<p>Strona nie zapisuje na Twoim urządzeniu plików cookies, nie używa narzędzi analitycznych, reklamowych ani pikseli śledzących. Czcionki i grafiki są hostowane na tym samym serwerze, więc Twoja przeglądarka nie łączy się z serwerami osób trzecich. Dlatego nie wyświetlamy banera zgody na cookies.</p>
<h2>Aplikacja iAtlas (po uruchomieniu)</h2>
<p>Aplikacja korzysta z pamięci przeglądarki lub urządzenia (np. localStorage) wyłącznie w zakresie niezbędnym do świadczenia usługi: utrzymania sesji po zalogowaniu, zapamiętania wyboru języka i zabezpieczenia konta. Takie zapisy nie wymagają zgody, ponieważ są konieczne do działania usługi, o którą prosisz. Jeśli w przyszłości dodamy analitykę lub inne narzędzia niebędące niezbędnymi, poprosimy Cię o zgodę przed ich włączeniem i zaktualizujemy ten dokument.</p>
<h2>Jak usunąć zapisane dane</h2>
<p>Możesz je usunąć w ustawieniach przeglądarki lub wylogowując się z aplikacji. Szczegóły dotyczące danych osobowych znajdziesz w <a href="{PRIVACY_URL}">polityce prywatności</a>.</p>
"""),
"en": ("Cookie Policy", """
<p class="lead">Last updated: {DATE}.</p>
<h2>The iatlas.pl website</h2>
<p>The website does not store cookies on your device and uses no analytics, advertising tools or tracking pixels. Fonts and graphics are self-hosted, so your browser does not connect to third-party servers. For this reason we do not show a cookie consent banner.</p>
<h2>The iAtlas app (after launch)</h2>
<p>The app uses browser or device storage (such as localStorage) only where strictly necessary to provide the service you request: keeping you signed in, remembering your language choice and securing your account. Such storage does not require consent. If we later add analytics or other non-essential tools, we will ask for your consent before enabling them and update this document.</p>
<h2>How to delete stored data</h2>
<p>You can delete it in your browser settings or by signing out of the app. For personal data, see the <a href="{PRIVACY_URL}">privacy policy</a>.</p>
"""),
}

TERMS = {
"pl": ("Regulamin", """
<p class="lead">Obowiązuje od: {DATE}. Regulamin dotyczy strony iatlas.pl oraz aplikacji iAtlas (dalej: „Usługa”). Część dotycząca konta i płatności zacznie obowiązywać w dniu uruchomienia aplikacji.</p>

<h2>1. Usługodawca</h2>
<p>Usługę świadczy: {OP}, {ADDR}{NIP_PL}, kontakt: {MAIL} (dalej: „Usługodawca”).</p>

<h2>2. Czym jest iAtlas</h2>
<p>iAtlas to narzędzie do planowania i rejestrowania treningów: własny plan, atlas ćwiczeń z opisem techniki, dziennik treningów i biegów, wykresy postępów oraz – jeśli jest dostępna – współpraca z trenerem. Usługa ma charakter informacyjny i organizacyjny.</p>

<h2>3. Ważne ostrzeżenie dotyczące zdrowia</h2>
<p>iAtlas nie jest wyrobem medycznym i nie zastępuje porady lekarza, fizjoterapeuty ani dietetyka. Przed rozpoczęciem aktywności fizycznej, zwłaszcza po kontuzji lub przy chorobach przewlekłych, skonsultuj się z lekarzem. Ćwiczysz na własną odpowiedzialność; w razie bólu, zawrotów głowy lub złego samopoczucia przerwij trening.</p>

<h2>4. Wymagania techniczne</h2>
<p>Do korzystania z Usługi potrzebne są: urządzenie z dostępem do internetu, aktualna przeglądarka lub system iOS / Android, oraz adres e-mail.</p>

<h2>5. Konto</h2>
<ol>
<li>Konto zakładasz, podając adres e-mail i hasło. Usługa jest przeznaczona dla osób, które ukończyły 16 lat; młodsze osoby potrzebują zgody opiekuna prawnego.</li>
<li>Jesteś zobowiązany podawać prawdziwe dane, chronić hasło i nie udostępniać konta innym osobom.</li>
<li>Możesz w każdej chwili usunąć konto. Dane usuwamy zgodnie z polityką prywatności.</li>
<li>Możemy zablokować konto, jeśli narusza ono Regulamin lub prawo, albo zagraża bezpieczeństwu Usługi – po uprzednim wezwaniu do zaprzestania naruszeń, o ile jest to możliwe.</li>
</ol>

<h2>6. Okres próbny i płatności</h2>
<p>Zasady okresu próbnego, ceny, sposób płatności i rozliczania subskrypcji zostaną opublikowane przed uruchomieniem sprzedaży i podane przy zamawianiu, przed zawarciem umowy. Cena zawiera podatek VAT, jeśli ma zastosowanie. Okres próbny nie przedłuża się automatycznie w płatną subskrypcję bez wyraźnego potwierdzenia przez Ciebie zakupu.</p>

<h2>7. Odstąpienie od umowy (konsumenci)</h2>
<p>Jeśli jesteś konsumentem, masz prawo odstąpić od umowy zawartej na odległość w ciągu 14 dni bez podania przyczyny, wysyłając oświadczenie na {MAIL}. Jeśli na Twoje wyraźne żądanie świadczenie rozpoczęło się przed upływem tego terminu, a Ty zostałeś o tym poinformowany, w razie odstąpienia zapłacisz za dotychczas wykonane świadczenie proporcjonalnie do jego zakresu. Prawo odstąpienia nie przysługuje w przypadkach wskazanych w przepisach, np. po pełnym wykonaniu usługi za Twoją wyraźną zgodą i po utracie przez Ciebie tego prawa, o czym zostaniesz poinformowany przed zakupem.</p>

<h2>8. Reklamacje</h2>
<p>Reklamację dotyczącą działania Usługi możesz przesłać na {MAIL}, opisując problem i podając adres e-mail konta. Odpowiemy w ciągu 14 dni. Konsumentowi przysługują uprawnienia z tytułu niezgodności treści lub usługi cyfrowej z umową przewidziane w przepisach prawa.</p>

<h2>9. Treści użytkownika</h2>
<p>Dane, które wprowadzasz do aplikacji (plany, wpisy, zdjęcia, wiadomości), pozostają Twoje. Udzielasz Usługodawcy niewyłącznej licencji w zakresie niezbędnym do ich przechowywania i wyświetlania w ramach Usługi. Nie wolno wprowadzać treści bezprawnych ani naruszających prawa osób trzecich. Zdjęcia i dane o zdrowiu przetwarzamy tylko po wyrażeniu przez Ciebie zgody, zgodnie z polityką prywatności.</p>

<h2>10. Własność intelektualna</h2>
<p>Układ, oprogramowanie, teksty, opisy ćwiczeń i oznaczenia iAtlas są chronione prawem. Możesz korzystać z nich wyłącznie na własny użytek w ramach Usługi. Zabronione jest kopiowanie baz ćwiczeń i treści w celach komercyjnych oraz automatyczne pobieranie danych (scraping).</p>

<h2>11. Odpowiedzialność</h2>
<p>Usługodawca odpowiada za szkody na zasadach ogólnych przewidzianych w prawie. Nie ponosi odpowiedzialności za skutki treningu wykonywanego niezgodnie ze wskazówkami, bez konsultacji lekarskiej, mimo przeciwwskazań lub za przerwy w działaniu wynikające z przyczyn niezależnych od niego. Powyższe nie wyłącza ani nie ogranicza odpowiedzialności, której zgodnie z prawem nie można wyłączyć ani ograniczyć, w tym wobec konsumentów.</p>

<h2>12. Zmiany Regulaminu</h2>
<p>Możemy zmienić Regulamin z ważnych przyczyn, np. zmiany prawa, zakresu funkcji lub względów bezpieczeństwa. O zmianie poinformujemy z wyprzedzeniem co najmniej 14 dni. Jeśli nie zgadzasz się ze zmianą, możesz usunąć konto przed jej wejściem w życie.</p>

<h2>13. Prawo właściwe i spory</h2>
<p>Do umów stosuje się prawo polskie, z zastrzeżeniem, że konsument z innego państwa nie traci ochrony przyznanej mu bezwzględnie obowiązującymi przepisami swojego państwa zamieszkania. Konsument może skorzystać z pozasądowych metod rozwiązywania sporów, w tym mediacji lub postępowania przed Wojewódzkim Inspektorem Inspekcji Handlowej, a także zwrócić się o pomoc do miejskiego (powiatowego) rzecznika konsumentów. Spory rozstrzyga sąd właściwy według przepisów ogólnych.</p>

<h2>14. Kontakt</h2>
<p>{MAIL}. Dane Usługodawcy znajdziesz w punkcie 1.</p>
"""),
"en": ("Terms of Service", """
<p class="lead">In force from: {DATE}. These terms cover the iatlas.pl website and the iAtlas app (the “Service”). The account and payment parts apply from the day the app launches.</p>

<h2>1. Provider</h2>
<p>The Service is provided by: {OP}, {ADDR}{NIP_EN}, contact: {MAIL} (the “Provider”).</p>

<h2>2. What iAtlas is</h2>
<p>iAtlas is a tool for planning and logging workouts: your own plan, an exercise atlas with technique notes, a workout and run log, progress charts and – where available – working with a trainer. The Service is informational and organisational.</p>

<h2>3. Important health warning</h2>
<p>iAtlas is not a medical device and does not replace advice from a doctor, physiotherapist or dietitian. Before starting physical activity, especially after an injury or with a chronic condition, consult a doctor. You exercise at your own risk; stop if you feel pain, dizziness or unwell.</p>

<h2>4. Technical requirements</h2>
<p>You need a device with internet access, a current browser or iOS / Android, and an email address.</p>

<h2>5. Account</h2>
<ol>
<li>You create an account with an email address and password. The Service is intended for people aged 16 and over; younger users need a parent or guardian’s consent.</li>
<li>You must give accurate information, keep your password safe and not share your account.</li>
<li>You can delete your account at any time. Data is erased as described in the privacy policy.</li>
<li>We may suspend an account that breaches these terms or the law, or endangers the security of the Service – after asking you to stop the breach, where possible.</li>
</ol>

<h2>6. Free trial and payments</h2>
<p>Trial rules, prices, payment methods and subscription billing will be published before sales start and shown at checkout, before you enter into a contract. Prices include VAT where applicable. A free trial will not turn into a paid subscription without your explicit confirmation of the purchase.</p>

<h2>7. Withdrawal (consumers)</h2>
<p>If you are a consumer, you may withdraw from a distance contract within 14 days without giving a reason by emailing {MAIL}. If, at your explicit request, performance began before the end of that period and you were informed of this, then on withdrawal you pay proportionally for what has already been provided. The right of withdrawal does not apply in cases listed by law, for example after full performance with your explicit consent and your acknowledgement that you lose the right, as explained to you before purchase.</p>

<h2>8. Complaints</h2>
<p>Send complaints about the Service to {MAIL}, describing the issue and the email of your account. We will reply within 14 days. Consumers keep their statutory rights where digital content or a digital service does not conform to the contract.</p>

<h2>9. User content</h2>
<p>Data you enter in the app (plans, entries, photos, messages) remains yours. You grant the Provider a non-exclusive licence to the extent necessary to store and display it within the Service. You must not enter unlawful content or content that infringes third-party rights. Photos and health data are processed only after you give consent, as set out in the privacy policy.</p>

<h2>10. Intellectual property</h2>
<p>The layout, software, texts, exercise descriptions and the iAtlas marks are protected by law. You may use them only for your own purposes within the Service. Copying exercise databases or content for commercial purposes and automated scraping are prohibited.</p>

<h2>11. Liability</h2>
<p>The Provider is liable under the general rules of law. The Provider is not liable for the consequences of training done contrary to guidance, without medical advice, despite contraindications, or for interruptions caused by factors beyond its control. Nothing here excludes or limits liability that cannot be excluded or limited by law, including towards consumers.</p>

<h2>12. Changes to the terms</h2>
<p>We may change these terms for valid reasons such as a change in law, features or security. We will give at least 14 days’ notice. If you disagree, you may delete your account before the change takes effect.</p>

<h2>13. Governing law and disputes</h2>
<p>Polish law governs the contract, provided that a consumer in another country does not lose the protection of mandatory provisions of their country of residence. Consumers may use out-of-court dispute resolution, including mediation or proceedings before a Provincial Inspector of the Trade Inspection, and may seek help from a consumer ombudsman. Disputes are decided by the competent court under general rules.</p>

<h2>14. Contact</h2>
<p>{MAIL}. Provider details are in section 1.</p>
"""),
}
