# LastSlot Lab

**Dwa telefony. Jeden wolny termin. Jeden żeton.**

Alex i Sam próbują zarezerwować ostatnią godzinę w pracowni. Alex wygrywa, podchodzi do urządzenia i naciska „Wydaj żeton”. W połowie ruchu mechanizmu telefon traci połączenie. Na ekranie pojawia się „Ponów”.

**Co właściwie powinno się powtórzyć?**

[Zacznij tutaj](#start) · [Plan i postęp](#plan) · [Jak mierzyć](#dowody) · [Praca z AI](#mentor) · [Powrót po przerwie](#dziennik) · [Jak pokazać projekt](#pokaz)

> **Stan projektu.** To program samodzielnej budowy laboratorium na 12–18 miesięcy. Działanie fizycznego stanowiska pozostaje do sprawdzenia. Plan, zadania, kryteria i dziennik mieszczą się w tym README na `main`. Do pracy wystarczy ten dokument. Starsze ćwiczenia są opcjonalne.

## Start

**Pierwsze 15 minut.** Na razie wystarczy kartka albo notatnik w telefonie. Chodzi o ostatni termin we wtorek o 18.00. Alex nacisnął „Rezerwuję”. Nie otrzymał odpowiedzi. Sam chce tę samą godzinę.

1. Na kartce narysuj dwie historie, które z perspektywy Alexa wyglądają identycznie.
2. Dla każdej zapisz, co widzi osoba prowadząca pracownię i co może się wydarzyć, gdy Sam naciśnie „Rezerwuję”.
3. Napisz dokładnie jedno zdanie, które wyświetlisz Alexowi. Przeczytaj je na głos. Czy w którejś historii obiecujesz za dużo?
4. Wybierz jedną dodatkową obserwację, która pozwoli rozróżnić te historie. Zapisz przewidywany wynik w obu przypadkach.

Zatrzymaj się tutaj na własną próbę. **Pierwszy rezultat to Twoja kartka.** Przy komputerze zacznij własną implementację od [L01](#l01). Płytka, drukarka i serwer mogą poczekać. W repozytorium są starsze przykłady rozwiązań. Zostaw je zamknięte do czasu własnej próby.

### Co ma być widać na końcowym filmie

Dwa prawdziwe telefony rywalizują o jedno stanowisko. Zwycięzca prosi o wydanie żetonu. W pierwszej próbie żeton trafia do tacki. W drugiej zatrzymuje się tuż za czujnikiem. Telefon w obu próbach ma ten sam objaw. Recenzent dostaje nagranie, zapis zdarzeń i wersje oprogramowania. Potrafi odtworzyć usterkę, wskazać brakujący dowód i sprawdzić, czy poprawka działa.

Taki sposób badania oprogramowania z rzeczywistym urządzeniem to **Hardware-in-the-Loop (HIL)**. Maszyna będzie jednocześnie przedmiotem eksperymentu i narzędziem do sprawdzania kolejnych zmian.

```mermaid
flowchart TD
    A["Telefon Alexa"] --> C["Serwis rezerwacji i baza"]
    B["Telefon Sama"] --> C
    C --> D["Wynik rywalizacji"]
    D --> E["Telefon zwycięzcy"]
    E -->|BLE| F["Urządzenie i mechanizm"]
    F --> G["Fizyczny los żetonu"]
    F --> H["Ślad z czujnika"]
    G --> I["Niezależna obserwacja"]
    H --> J["Porównanie przebiegów"]
    I --> J
    E --> J
```

Strzałki pokazują, co porównujesz w doświadczeniu. Ty zdecydujesz, gdzie biegną granice odpowiedzialności, jakie informacje przesyłasz i które elementy mogą pracować bez sieci.

## Plan

**Jak korzystać z planu.** Po własnej próbie wpisz w ostatniej kolumnie stan i krótki wynik lub link do dowodu. Na początek wystarczy jeden aktywny etap. Gdy wracasz po przerwie, przeczytaj [ostatnią notatkę](#dziennik). Jeżeli jest pusta, zacznij od pierwszego wiersza bez dowodu.

| Etap | Kiedy | Co pokażesz | Stan i dowód |
| --- | --- | --- | --- |
| [L01](#l01) | Tyg. 1–2 | Brak odpowiedzi w Compose i TalkBack | Start tutaj |
| [L02](#l02) | Tyg. 3–4 | Restart, ponowienie i zmiana konta | — |
| [L03](#l03) | Tyg. 5–6 | Utrata BLE i brakujące zdarzenie | — |
| [L04](#l04) | Tyg. 7–12 | Dwóch klientów, dwa procesy API i jeden zwycięzca | — |
| [L05](#l05) | Mies. 4 | Ręczny mechanizm i kontrolowane zacięcie | — |
| [L06](#l06) | Mies. 5–6 | Czujnik, firmware i niezależny pomiar | — |
| [L07](#l07) | Mies. 7–8 | Awaria podczas wydania i bezpieczny powrót | — |
| [L08](#l08) | Mies. 9–10 | Powtarzalna próba na sprzęcie dla konkretnej wersji | — |
| [L09](#l09) | Mies. 11–12 | Cyfrowa rekonstrukcja i ocena diagnoz AI | — |
| [L10](#l10) | Mies. 13–18, opcja | Inna osoba przeprowadza własny eksperyment | — |

### Rytm pracy

- **Na początek** przyjmij roboczo 10 godzin tygodniowo. Poświęć 6 h na jedno doświadczenie, 2 h na kodowanie, diagnozę lub obronę projektu z pamięci i 2 h na informację zwrotną, rozmowy techniczne lub użytkowników. Po dwóch tygodniach popraw te proporcje na podstawie rzeczywistego czasu.
- **Co dwa tygodnie** zostaw mały pokaz. Usterka, którą umiesz wywołać na żądanie, też jest wynikiem. Nie oznaczaj usterki jako naprawionej bez powtórnej próby.
- **Co sześć tygodni** zapytaj, którą decyzję umiesz już podjąć bez AI, czego nadal nie potrafisz sprawdzić i co warto odłożyć. Wybierz jedną lukę na kolejny cykl. Po L03, L04 i L07 porównaj swoje dowody z wymaganiami kilku aktualnych ofert pracy. Wybierz umiejętność, którą potrafisz już pokazać, i jedną, której jeszcze brakuje.
- **Jeżeli utkniesz**, zmniejsz zakres do jednej obserwacji i jednej kontroli. Bez sprzętu wykonaj symulację, oznacz fizyczny test jako otwarty i przejdź do niezależnego zadania. Nie nadrabiaj dat kosztem dowodów.
- **Poza pierwszą wersją** zostają płatności, prawdziwe dane klientów, dostęp do cudzych urządzeń i publiczne sterowanie mechanizmem. Pierwsza wersja ma wiarygodnie rozliczyć jeden żeton.

### Trzy warunki, które musisz obronić

1. **Rezerwacja.** Dla tego samego terminu może istnieć najwyżej jedna aktywna rezerwacja. Dawne potwierdzenie i aktualne uprawnienie do odbioru mogą się różnić.
2. **Wydanie.** Jedno uprawnienie nie może doprowadzić do wydania drugiego żetonu ani do wydania go innej osobie. Osobno zmierz sytuacje, w których osoba uprawniona nie dostała nic.
3. **Uczciwy wynik.** Wyświetlany komunikat musi mieć pokrycie w obserwacjach. „Nie wiem” bywa właściwe przy awarii. System, który zawsze odpowiada „nie wiem”, oblewa normalną próbę.

## L01

### Zniknęła odpowiedź. Co widzi i słyszy Alex?

**Tydzień 1 · Kotlin.** Weź zdanie z kartki. Wymyśl minimalny przykład, w którym to zdanie mogłoby wprowadzić użytkownika w błąd. Zdecyduj, co dokładnie sprawdzi pierwszy test. Uruchom go przed poprawką. Sprawdź, czy test wykrył właśnie ten błąd, który miałeś na myśli. Potem wprowadź najmniejszą zmianę i spróbuj ponownie.

**Tydzień 2 · Android.** Zbuduj jeden ekran Compose z kontrolowanym źródłem odpowiedzi. W czasie ręcznego ponowienia dostarcz spóźnioną odpowiedź. Przewidź komunikat czytnika, sprawdź go na telefonie i zapisz różnicę. Powtórz próbę po odtworzeniu ekranu.

- [ ] Mam pierwszą prognozę, wynik nieudanego testu, poprawkę i wynik ponownej próby.
- [ ] Potrafię odróżnić potwierdzenie, odmowę i brak odpowiedzi. Pokazuję test UI oraz osobny odsłuch TalkBack.
- [ ] Uruchomiłem własny test w czystym środowisku CI i umiem powiązać wynik z wersją kodu.
- [ ] W 90 sekund pokazuję awarię, kontrolę i jedno ograniczenie symulacji. Po angielsku wyjaśniam koszt błędnego komunikatu.

**Zmiana warunku.** Alex naciska „Ponów”, zanim poprzednia operacja przestanie się wykonywać. Co z pierwotnego testu nadal ma sens?

## L02

### Kto odziedziczy oczekującą operację?

**Tydzień 3 · Room i cykl życia.** Alex czeka na wynik. Proces znika. Sam loguje się na tym samym telefonie. Wybierz trzy chwile przerwania i rozpisz stan ekranu oraz lokalnego zapisu dla każdej. Wykonaj próbę po rzeczywistym zakończeniu procesu. Porównaj z samym odtworzeniem ekranu.

**Tydzień 4 · WorkManager, Coroutines i Flow.** Sieć wraca dokładnie wtedy, gdy użytkownik ponawia operację. Zmień kolejność zakończenia prób, anuluj jedną z nich i dostarcz spóźniony wynik. Zaprojektuj sposób sprawdzenia, co rzeczywiście wyszło z telefonu.

- [ ] Potwierdzam zmianę procesu, wracam do tego samego konta i osobno do innego konta.
- [ ] Sprawdzam odczyt, wysyłkę i obsługę wyniku. Na ekranie Sama i w jego żądaniach nie pojawiają się dane Alexa.
- [ ] Odróżniam jedno działanie ponowione dwa razy od dwóch świadomych decyzji o identycznej treści.
- [ ] Wskazuję, co sprawdziłem na systemowym harmonogramie, a co tylko w teście kontrolowanym. Bronię wyboru jednej reguły do późniejszego KMP.

**Zmiana warunku.** Konto zmienia się między decyzją o wysłaniu a uzyskaniem danych sesji. Jak to zauważysz? Jaką część dowodu musi później dostarczyć serwer?

## L03

### Urządzenie milczało czy telefon przestał słuchać?

**Tydzień 5 · Bluetooth Low Energy.** Wybierz dostępne urządzenie z udokumentowaną usługą GATT albo płytkę z prostym źródłem zdarzeń. Wystarczy jedna zmieniająca się wartość. Sprawdź odmowę uprawnień, zwykłą subskrypcję, wygaszenie ekranu, rozłączenie i powrót. Określ, po czym poznasz wznowienie odbioru.

**Tydzień 6 · Próba z błędnym licznikiem.** Przygotuj kontrolowaną historię 20 zdarzeń. Usuń numer 7 i powiel numer 8. Liczba wpisów nadal wynosi 20. W osobnej próbie dwa różne zdarzenia mają identyczną wartość. Czy Twój sposób sprawdzania umie rozróżnić te historie?

- [ ] Znam źródło oczekiwanych zdarzeń, model telefonu, wersję systemu i wersję oprogramowania urządzenia.
- [ ] Odtworzyłem rozłączenie i powrót na prawdziwym sprzęcie trzy razy. Potrafię pokazać, gdzie kończy się moja obserwacja.
- [ ] Odróżniam utratę internetu przy działającym BLE od utraty BLE przy działającym internecie.
- [ ] Podaję wyniki syntetycznego przypadku 7/8 oddzielnie od pomiarów radiowych.

**Zmiana warunku.** Urządzenie po restarcie powtarza numery zdarzeń. Jak sprawdzisz, czy zniknęło coś ważnego?

[Wróć do planu](#plan)

## L04

### Kto wygrał, kiedy oba telefony pokazały sukces?

**Tygodnie 7–8 · Kotlin, Spring Boot i PostgreSQL.** Uruchom dwa procesy API korzystające z jednej bazy. Przeprowadź wyścig przez HTTP. Najpierw udowodnij, że żądania naprawdę nakładały się w czasie. Następnie sprawdź wynik niezależnym odczytem bazy. W kolejnych seriach zmieniaj osobno kolejność startu i poziom izolacji. Wyjaśnij różnice na przykładzie dwóch konkretnych transakcji.

**Tygodnie 9–10 · Ponowienia i tożsamość.** Zasymuluj utratę odpowiedzi po zatwierdzeniu transakcji. Powtórz doświadczenie po wycofaniu transakcji. Określ limit ponowień, sposób rozłożenia ich w czasie i to, co zobaczy użytkownik po ich wyczerpaniu. Zmień treść żądania przy tym samym kluczu ponowienia, potem zmień właściciela sesji. Narysuj przepływ logowania i odświeżenia sesji w wybranym rozwiązaniu OAuth/OIDC. Co wolno ujawnić każdemu użytkownikowi?

**Tygodnie 11–12 · Kotlin Multiplatform.** Wybierz jedną regułę potrzebną w obu aplikacjach klienckich. Przenieś ją do KMP. Sprawdź te same przypadki na Androidzie i w drugim wybranym środowisku, np. na JVM na komputerze. Porównaj z kosztem dwóch osobnych implementacji. Podłącz starszą wersję aplikacji do zmienionego API.

- [ ] Pokazuję ślad obu procesów, stan bazy oraz wynik widziany przez każdego klienta. Rozróżniam liczbę prób od liczby aktywnych rezerwacji.
- [ ] Umiem odtworzyć oba przypadki utraty odpowiedzi. Każdy z nich ma własną próbę kontrolną.
- [ ] Na koncie Sama nie da się odczytać potwierdzenia Alexa nawet po ponowieniu, zmianie konta lub wygaśnięciu sesji w trakcie żądania.
- [ ] Potrafię obronić jedną wspólną regułę i jedną pozostawioną na Androidzie. Mam wynik z obu środowisk.

**Zmiana warunku.** Alex anulował rezerwację, Sam właśnie zajął termin. Przychodzi spóźnione „sukces” z pierwszej próby Alexa. Czy na obu telefonach da się wyjaśnić całą historię bez przyznania dwóch praw do odbioru?

## L05

### Jak sprawić, żeby jednym ruchem wydać dokładnie jeden żeton?

**Miesiąc 4 · Mechanika.** Najpierw porusz mechanizmem ręcznie. W pierwszych 12 godzinach pracy zmierz kilka żetonów, narysuj dwie różne zasady wydawania i zbuduj jedną tanią makietę. Wskaż, gdzie spodziewasz się zacięcia, gdzie może przejść drugi żeton i jak to zobaczysz. Na tym etapie wystarczy karton.

**Dopiero po własnym szkicu** zapisz wymagane wymiary, dopuszczalne odchyłki, kierunek ruchu i kolejność montażu. Możesz wtedy poprosić Claude 3D Builds o wariant do porównania. Zachowaj swój szkic. Wskaż jedną różnicę między projektami i ustal pomiar, który rozstrzygnie wybór. Przed pełnym wydrukiem sprawdź najważniejsze pasowanie na małej próbce.

- [ ] Potrafię uzasadnić wybór wariantu liczbami. Podaję wymiar z projektu, wynik pomiaru części i wpływ różnicy na ruch.
- [ ] Przeprowadziłem serię z przynajmniej dwoma oznaczonymi żetonami w magazynku. Potrafię wywołać zacięcie przed i za planowanym miejscem pomiaru.
- [ ] Inna osoba może odtworzyć montaż z mojego opisu. Oddzielnie oznaczam, co sprawdziłem w CAD, na makiecie i na wydruku.

**Zmiana warunku.** Zmień tylko grubość jednego żetonu. Przed próbą wskaż, w którym miejscu zobaczysz pierwszą różnicę. Jeśli nie masz dostępu do wydruku, zostaw sprawdzenie pasowania otwarte.

## L06

### Co naprawdę zmierzyła elektronika?

**Miesiąc 5 · Od światła do liczby.** Rozważ barierę podczerwieni. Narysuj obwód, wskaż drogę prądu i przewidź napięcie na wejściu przy świetle i po zasłonięciu. Sprawdź zakresy w dokumentacji konkretnych elementów i płytki. Przed podłączeniem do ESP32 zweryfikuj zgodność poziomów. Zmierz sygnał. Zmień oświetlenie, prędkość ruchu i położenie czujnika, po jednym czynniku naraz.

**Miesiąc 6 · ESP32, C/C++ i BLE.** Prześledź jeden impuls od wejścia do telefonu. Ustal, jak krótkie zdarzenie potrafisz zobaczyć, a jakiego możesz nie zauważyć. Porównaj sygnał zewnętrzny, czas rejestracji przez firmware i czas odbioru w aplikacji. Uzasadnij wybór sposobu odczytu oraz podział pracy między zadania FreeRTOS na podstawie pomiarów.

- [ ] Mam przewidywanie, własny pomiar z jednostką i opis ograniczeń przyrządu. Potrafię powiedzieć, które zdarzenie fizyczne mogło dać ten sam sygnał.
- [ ] Pokazuję dwa podobne odczyty czujnika przy różnej zawartości tacki. Porównuję je z niezależnym nagraniem.
- [ ] Znam zachowanie urządzenia po restarcie, zapełnieniu bufora i rzeczywistej utracie BLE. Umiem oszacować, ile danych mogło zniknąć.
- [ ] Zmieniłem jedną rzecz po pomiarze i powtórzyłem serię w tych samych warunkach.

**Zmiana warunku.** Nowy firmware wysyła zdarzenia w innej kolejności. Stary telefon nadal działa. Co możesz z jego zapisu wywnioskować o ruchu żetonu?

[Wróć do planu](#plan)

## L07

### Czy „Ponów” może wydać drugi żeton?

**Miesiące 7–8 · Połącz wszystkie warstwy.** Dwa telefony, dwa konta, jeden termin, fizyczny magazynek. Zacznij od ręcznego ruchu. Przed dołożeniem napędu zdecyduj, kiedy urządzenie ma odmówić ruchu i kiedy potrzebuje człowieka. Ustal też, co ma prawo zrobić użytkownik bez internetu. Rozpisz co najmniej dwa rozwiązania i koszt pomyłki w każdym z nich.

> Próby z napędem prowadź na osłoniętym, nadzorowanym stanowisku niskonapięciowym. Sprawdź możliwość przerwania ruchu i odłączenia zasilania. Przeszkody ustawiaj przy odłączonym napędzie. Jeżeli nie da się bezpiecznie wykonać próby, zostań przy ruchu ręcznym i zaznacz zakres symulacji.

- [ ] Przed pierwszą serią ustaliłem [kryteria i sposób liczenia](#dowody). Sprawdziłem również zachowanie przegranego i poprzedniego właściciela rezerwacji.
- [ ] Wykonałem próbę od rezerwacji do tacki. W oddzielnych przebiegach tracę potwierdzenie, zatrzymuję żeton i restartuję urządzenie. Po każdej awarii sprawdzam kolejną sesję.
- [ ] Potrafię wyjaśnić, co pozostało po restarcie, kto może wznowić pracę oraz jak klient odzyska informację o wyniku. Mierzę też, jak długo stanowisko jest niedostępne.
- [ ] Wskazuję jeden przypadek, w którym same logi aplikacji i serwera nie wystarczają do oceny poprawności.

**Zmiana warunku.** Zatrzymany żeton Alexa spada dopiero podczas odbioru Sama. Które wcześniejsze wnioski trzeba wycofać? Czy wynik zależy od tego, kiedy zakończyłeś film?

## L08

### Czy tę samą usterkę da się odtworzyć po zmianie kodu?

**Miesiące 9–10 · HIL i dostarczanie wersji.** Zaprojektuj próbę, którą operator może wykonać przed poprawką i po niej. Wybierz jeden powtarzalny bodziec, np. zanik łączności w określonej fazie ruchu. Zdefiniuj z góry, po czym poznasz dwie porównywalne próby. Zmierz rozrzut momentu wprowadzenia awarii.

**Granica zaufania.** Publiczne CI wykonuje symulację bez dostępu do stanowiska i jego sekretów. Osobną próbę na sprzęcie zatwierdza lokalny operator po sprawdzeniu konkretnej wersji kodu i artefaktów. Sam fakt obecności kodu na `main` nie upoważnia do ruchu. Agent AI, treść zgłoszenia i niezaufany kod nie mogą sterować urządzeniem. Przerwany przebieg wymaga kontroli stanu stanowiska.

- [ ] Raport wiąże identyfikator próby z dokładną wersją aplikacji, serwera, firmware i mechaniki. Obejmuje wynik symulacji, fizyczną kontrolę, nagranie, oś czasu i rozbieżności.
- [ ] Na żądanie powtarzam wadliwy przebieg i jego kontrolę. Po zatrzymaniu w połowie wykazuję, w jakim stanie rozpoczyna się następna próba.
- [ ] Wycofuję wadliwą wersję w środowisku testowym. Odtwarzam kopię danych w izolacji i sprawdzam, czy dawne wydanie żetonu jest nadal widoczne i jak system traktuje odbiory późniejsze od kopii.

**Zmiana warunku.** Zanim operator uruchomił test, na `main` pojawiła się kolejna zmiana. Jak udowodnisz, która wersja rzeczywiście poruszyła mechanizmem?

## L09

### Czy potrafisz obalić diagnozę własnego systemu?

**Miesiące 11–12 · Rekonstrukcja, eksperyment, obrona.** Wybierz trudny incydent. Zbuduj cyfrową rekonstrukcję, którą da się zatrzymać i cofnąć bez poruszania urządzeniem. Odróżnij na niej pomiary, przypuszczenia i luki. Zanim nazwiesz model cyfrowym bliźniakiem, sprawdź, czy potrafi przewidzieć wynik nowej próby fizycznej. Zapisz błąd przewidywania.

Przygotuj serię kontrolowanych awarii. Zachowaj parametry i ziarno losowania symulacji. Odłóż całe, niewidziane wcześniej warianty usterek do końcowej oceny. Ukryj prawdziwą przyczynę także w nazwach plików. Zbierz niezależne diagnozy człowieka, prostej reguły i AI na tych samych danych. Opcjonalny serwer MCP może udostępniać wyłącznie odczyt zanonimizowanych śladów.

- [ ] Przed oceną określiłem, kiedy właściwą odpowiedzią będzie „za mało danych”. Porównuję trafienia, błędne pewne diagnozy, odmowy, czas i koszt. Podaję liczebność próby.
- [ ] Potrafię pokazać, czy AI poprawia wynik względem prostej reguły. Mam też przypadek, w którym należało poprosić o dodatkowy pomiar.
- [ ] Recenzent może odtworzyć incydent bez podpowiedzi. Jeśli przeprowadziłem tylko własną próbę od zera, zaznaczam to wprost.
- [ ] Bronię decyzji o wydaniu lub wstrzymaniu wersji. Podaję jeden odrzucony pomysł oraz dowód, który zmieniłby moją decyzję.

**Zmiana warunku.** Usuń zapis z jednego źródła. Które diagnozy powinny stracić wiarygodność? Sprawdź, czy faktycznie ją tracą.

## L10

### Drugie stanowisko, drugi użytkownik albo zupełnie nowa hipoteza

**Miesiące 13–18 · Rozszerzenie opcjonalne.** Obserwuj, jak ktoś inny próbuje powtórzyć doświadczenie. Wybierz jedną przeszkodę, którą rzeczywiście napotkał. Przykładowo możesz przenieść próbę na inny mikrokontroler albo wykorzystać mechanizm rezerwacji LastSlot do przydzielania czasu w samym laboratorium. Rezerwacja czasu nie daje bezpośredniego dostępu do napędu.

- [ ] Samodzielnie sformułowałem pytanie badawcze, ustaliłem budżet, limit czasu, sposób pomiaru oraz warunek zakończenia prac.
- [ ] Porównałem próbę sprzed zmiany i po niej. Inna osoba może wykonać doświadczenie albo umiem wskazać konkretną barierę, która jej to uniemożliwia.
- [ ] Decyzję o dalszym rozwoju lub zamknięciu eksperymentu uzasadniłem wynikiem.

[Wróć do planu](#plan)

## Dowody

### Jeden objaw, trzy różne historie

W każdym wariancie telefon traci potwierdzenie. Zanim otworzysz zapis z kamery, spróbuj rozstrzygnąć wynik na podstawie tego, co mógł wiedzieć telefon w chwili wyświetlenia komunikatu. Potem porównaj go z tym, co naprawdę stało się na stanowisku.

| Wariant | Co wymuszasz | Co trzeba sprawdzić niezależnie |
| --- | --- | --- |
| A | Przerwanie przed ruchem | Czy mechanizm w ogóle ruszył, również po powrocie połączenia? |
| B | Zacięcie za czujnikiem | Gdzie został żeton i kiedy opuścił mechanizm? |
| C | Utrata odpowiedzi po wydaniu | Który żeton trafił do tacki i co wywołało ponowienie? |

**Punkt odniesienia.** W tym doświadczeniu „wydano” oznacza, że oznaczony żeton znalazł się w dostępnej dla odbiorcy, początkowo pustej tacce. Odbiór do ręki to osobne zdarzenie. Na początku przelicz zapas i włóż co najmniej dwa rozróżnialne żetony. Niezależnie od badanego czujnika zarejestruj drogę żetonu, położenie po próbie oraz stan przed następną rezerwacją i po niej. Rozlicz też sztuki zatrzymane wewnątrz. Nie resetuj stanowiska, zanim zapiszesz ten wynik.

**Wspólna oś czasu.** Nadaj próbie identyfikator. Zapisz wersje i warunki początkowe. Znajdź zdarzenie widoczne na filmie i w śladach systemu. Oszacuj przesunięcie zegarów oraz niepewność, uwzględniając czas jednej klatki. Jeśli nie da się ustalić kolejności dwóch zdarzeń, zaznacz to na osi. Zachowaj też dowód, że zaplanowana awaria wystąpiła we właściwym momencie.

### Jak oceniać serię od L07

Poniższe liczby są **propozycją pierwszego eksperymentu**. Ustal je przed próbą wraz z limitem czasu odpowiedzi i oknem obserwacji mechanizmu. Zmiana progu po zobaczeniu wyników rozpoczyna nową serię. Zachowaj również poprzednią.

- **Kontrola.** Cel to 20 udanych prób na 20 bez wstrzykiwania awarii. W każdej jeden zwycięzca, jedno uprawnione wydanie i prawdziwy komunikat w założonym czasie. Sprawdź też odmowę dla osoby bez uprawnienia.
- **Awarie.** Wykonaj po 5 prób A, B i C, za każdym razem z próbą ponowienia i obserwacją następnej sesji. Zapisz osobno brak wydania, opóźnienie, czas powrotu do pracy i liczbę interwencji człowieka.
- **Powód do zatrzymania.** Wystarczy jeden dodatkowy żeton, wydanie bez uprawnienia lub bezpodstawne potwierdzenie sukcesu. Zachowaj ślad, zdiagnozuj błąd, sprawdź poprawkę na tym przypadku i powtórz serię.
- **Dwa rodzaje niewiedzy.** Gdy telefon uczciwie pokazuje brak pewności, policz to jako jego odpowiedź. Gdy obserwator nie widzi tacki lub nie potwierdził awarii, oznacz próbę jako nierozstrzygniętą. Podaj jej numer i powtórz ją. Pokaż wszystkie podejścia, także odrzucone.
- **Granica wniosku.** Podaj wynik jako liczbę zdarzeń na liczbę prób dla konkretnej wersji i warunków. Nawet komplet udanych prób nie dowodzi, że podwójne wydanie nigdy się nie zdarzy.

## Mentor

**Zanim zapytasz AI**, zapisz własną prognozę i jedną obserwację, która by ją obaliła. Jeśli utkniesz, pokaż najkrótszy przebieg pozwalający zobaczyć problem. Poproś kolejno o pytanie, kontrprzykład, a dopiero później o wskazanie miejsca w dokumentacji. Po każdej wskazówce wykonaj własną próbę.

| Etapy | Co przynosisz na przegląd | Zadanie recenzenta |
| --- | --- | --- |
| L01–L03 | Przewidywanie, własny test i wynik | Zadać jedno pytanie o przyczynę |
| L04–L06 | Dwa warianty, koszt wyboru i pomiar | Znaleźć założenie, które może być fałszywe |
| L07–L09 | Własną specyfikację próby i dowody | Podważyć wniosek lub wskazać lukę w danych |
| L10 | Samodzielnie wybrany problem | Ocenić użyteczność po próbie innej osoby |

### Tekst do wklejenia na początku sesji

> Jesteś moim recenzentem w LastSlot Lab. Przeczytaj sekcję aktualnego etapu i ostatni wpis w Dzienniku tego README. Jeśli brakuje mojej próby, poproś o przewidywanie i poczekaj. Potem wskaż jedno nieudowodnione założenie i zadaj jedno pytanie. Poczekaj na odpowiedź. Na moją prośbę dawaj po jednej wskazówce. Pozostaw mi projekt, kod, testy, schemat i CAD. Nie otwieraj gotowych przykładów, nie edytuj plików, nie publikuj zmian i nie steruj sprzętem. Na końcu zmień jeden warunek i poproś mnie o obronę decyzji bez podpowiedzi.

**Sprawdzian po siedmiu dniach.** Bez historii czatu odtwórz kluczową decyzję na pustej kartce. Zmień jeden warunek, przewidź skutek, wykonaj małą próbę. Oznacz wynik jako „samodzielnie”, „po wskazówce” albo „do powtórki”. Jeżeli umiesz powtórzyć rozwiązanie, ale nie umiesz przewidzieć skutku zmiany, wróć do eksperymentu.

**Ćwiczenie na rozmowę techniczną.** Co sześć tygodni przeznacz 45 minut na jedną próbę bez AI. Przez 5 minut doprecyzuj założenia, przez 20 napisz z pamięci fragment lub rozrysuj przebieg, przez 10 szukaj kontrprzykładu, przez 10 broń decyzji po angielsku. Dobry materiał na początek to historia z brakującym numerem 7. Jak zmieniłbyś sposób analizy, gdyby zapis nie mieścił się w pamięci?

## Dziennik

**Jedno miejsce powrotu.** Aktualizuj sześć poniższych wierszy w tym README. Po zamknięciu etapu dopisz przy nim w [planie](#plan) zwięzły wynik i identyfikator wersji lub odsyłacz do dowodu. Historię wcześniejszych wpisów zachowa Git. Do wznowienia pracy wystarczy ostatni wpis i opis bieżącego etapu.

| Ostatnia sesja | Wpis |
| --- | --- |
| Data, etap i warunki | L01 · przed pierwszą próbą |
| Co przewiduję i dlaczego | — |
| Co zrobiłem sam i gdzie pomogło AI | — |
| Co zobaczyłem, w tym wynik kontroli | — |
| Czego nadal nie wiem i jak to rozstrzygnę | — |
| Następne 15 minut | Narysować dwie historie wtorkowej rezerwacji i napisać jedno zdanie dla Alexa. |

## Pokaz

**Film w 90 sekund.** Przez pierwsze 15 sekund pokaż dwa telefony i jeden termin. Przez 25 sekund pokaż awarię. Przez 30 sekund zestaw ekran z niezależnym dowodem. Ostatnie 20 sekund przeznacz na decyzję, powtórkę po zmianie i jedno ograniczenie. W L01 wystarczą ekran, głos TalkBack oraz kontrolowany przebieg. Później dodaj fizyczny mechanizm.

**Materiał na pachulski.dev.** Pokaż własny szkic, prognozę, różnicę względem propozycji Claude, pomiar wydruku i efekt jednej poprawki. Dla backendu zestaw dwa identyczne objawy z różnymi skutkami w bazie. Najciekawszy moment to ten, w którym konkretny pomiar zmusił Cię do zmiany zdania. Używaj danych syntetycznych. Przed publikacją usuń sekrety, identyfikatory urządzeń, prywatne powiadomienia i wizerunki osób bez zgody.

**Czy komuś w Polsce to się przyda?** Po powtarzalnej demonstracji porozmawiaj z 3–5 zespołami rozwijającymi aplikacje Android współpracujące ze sprzętem BLE. Zapytaj o ostatnią trudną do odtworzenia usterkę, czas stracony na diagnozę i dowód potrzebny do zaakceptowania poprawki. Jeśli problem się powtarza, zaproponuj jeden płatny pilotaż na danych testowych. Rezultatem może być odtwarzalna próba regresji i krótki raport. Sygnałem popytu będzie gotowość uzgodnienia przypadku, terminu i budżetu. Bez takiego sygnału zakończ eksperyment sprzedażowy i zachowaj wartość edukacyjną projektu.

**Open source.** Przed udostępnieniem projektu do ponownego użycia podejmij osobną decyzję o licencji na kod, dokumentację i pliki mechaniczne. Sprawdź pochodzenie użytych materiałów. Ten plan nie ustanawia licencji.

<details>
<summary>Dokumentacja do sprawdzenia po własnej próbie</summary>

- L01–L03 · [Testy Compose](https://developer.android.com/develop/ui/compose/testing), [testy dostępności](https://developer.android.com/guide/topics/ui/accessibility/testing), [BLE w tle](https://developer.android.com/develop/connectivity/bluetooth/ble/background).
- L04 · [Izolacja transakcji w PostgreSQL](https://www.postgresql.org/docs/17/transaction-iso.html), [idempotencja w usługach](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel04-bp04.html).
- L05–L06 · [Modelowanie pod druk 3D](https://help.prusa3d.com/pl/article/modelowanie-pod-druk-3d_164135), [Claude 3D Builds](https://support.claude.com/en/articles/19151300-get-started-with-claude-3d-builds), [wymiana danych BLE na ESP32-C3](https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/api-guides/ble/get-started/ble-data-exchange.html).
- L08–L10 · [Bezpieczeństwo GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use), [licencjonowanie repozytorium](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository).

</details>

<details>
<summary>Archiwum wcześniejszych ćwiczeń LastSlot · opcjonalne, zawiera rozwiązania</summary>

Cały aktualny plan Lab znajduje się powyżej. W archiwum zachowano [poprzednie wprowadzenie](https://github.com/trOnk12/lastslot/blob/79d3446025371c5101f9ddc31d5693360df97064/README.md), [starszy kurs](ROADMAP.md), [sprawdziany](docs/assessments.md) i [zadania rekrutacyjne](docs/interview/README.md). Stary harmonogram dotyczy tamtego kursu.

Po samodzielnym eksperymencie możesz porównać wynik z [symulacją w przeglądarce](lab/index.html) (otwórz lokalnie), [przykładem Kotlin](shared/README.md), [wyścigiem transakcji](database/README.md) i [oceną sugestii AI](assistant/README.md). [Opis weryfikacji](docs/verification.md) dotyczy tych przykładów.

</details>

[Wróć do pierwszych 15 minut](#start) · [Plan i postęp](#plan) · [Dziennik](#dziennik)
