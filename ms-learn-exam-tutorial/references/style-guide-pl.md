# Przewodnik stylu tutoriala (po polsku)

Ten plik jest jedynym miejscem, w którym zapisano formaty i konwencje. Szkielet pliku (części, kolejność, szablony) jest w `tutorial-template.md` - tam znajdziesz układ, tutaj zasady. Słowa w `{...}` to miejsca do uzupełnienia.

## 1. Język

**Twarda zasada: wszystkie terminy techniczne, nazwy produktów i pojęcia egzaminacyjne zostają po angielsku**, dokładnie tak, jak występują w Microsoft Learn, na liście umiejętności egzaminu, w CLI i w portalu (np. registry, repository, artifact, tag, digest, layer, manifest, image, container, replica, revision, scale rule, ingress, sidecar, node, push, pull, retention policy, private endpoint, content trust, trigger, task, build, deploy). Piszesz je po angielsku w nagłówkach, tabelach, prozie i ćwiczeniach (jedyny wyjątek to zapożyczenie "kontener" w prozie, patrz "Odmiana").

- **Pierwsze użycie w pliku:** angielski termin + krótka polska glosa w nawiasie, czyli co to jest zwykłymi słowami, np. "**registry** (rejestr - miejsce, gdzie trzymasz image)". **Potem tylko termin angielski.** Glosa to wyjaśnienie, nie zamiennik: nie wolno przetłumaczyć terminu na polski rzeczownik.
- **Kolejność zawsze: termin angielski jako nazwa, polskie wyjaśnienie w nawiasie.** Nigdy odwrotnie ("Rejestr (registry)" jest błędem).
- **Gęstość: najwyżej ok. 2 terminy angielskie w zdaniu.** Termin zostaje po angielsku, ale reszta zdania to naturalny polski. Nie układaj angielskich rzeczowników jeden za drugim; otocz termin krótkim polskim czasownikiem: "wysyłasz image do registry (push)". Powtórzenie terminu po polsku jako wyjaśnienie jest w porządku, zastąpienie go polskim słowem nie. Więcej terminów = podziel zdanie na dwa.
- **Odmiana (praktycznie):**
  - Zwykłe zapożyczenia IT, które Polacy i tak odmieniają, odmieniaj normalnie: tag (tagu, tagów, tagiem), build (buildu), commit (commitu), branch (brancha), workflow (workflowu), runner (runnera), manifest (manifestu). W prozie o kontenerach pisz **kontener** (kontenera, w kontenerze) - to zapożyczenie, nie kalka; w nagłówkach, tabelach i nazwach funkcji zostaje forma z Learn (container, Azure Container Apps).
  - **image** w kontekście kontenerów zawsze "image", nigdy "obraz".
  - Bez odmiany zostają terminy, które odmienione brzmią sztucznie: image, registry, repository, artifact, digest, layer, node, manifest list, replica, revision, ingress, sidecar. Przeformułuj zdanie: "w registry", "do repository", "dwa node". Nigdy "registry'ego", "repository'ów".
  - Nie twórz polskich czasowników od terminów ("pushować", "zbuildować"); pisz "zrób push" albo polski czasownik z terminem obok: "wysyłasz image (push)", "uruchamiasz build".
  - **Repo Git a repository produktu:** repozytorium kodu w zwykłym znaczeniu to "repo Git" albo "repozytorium Git" (odmiana dozwolona). Repository jako pojęcie produktu (np. repository w ACR) to "repository" po angielsku. Nazwy z interfejsu (np. Repository settings) zapisuj jak w interfejsie.
- **Dozwolony polski:** zwykłe słowa (plik, serwer, przycisk, opis), wyjaśnienia i spójniki. Termin techniczny nigdy.
- Żargon (YAML, JSON, REST API, fork, Docker, label, merge commit, runner i podobne) objaśnij przy pierwszym użyciu krótką glosą w nawiasie, np. "YAML (format pliku konfiguracyjnego z wcięciami)". Dotyczy to też polskich słów, które w IT znaczą co innego niż w życiu.
- Skróty rozwiń raz, po angielsku i po polsku, np. "CI (continuous integration - automatyczny build i testy po każdej zmianie)".
- Krótkie zdania. Zero niewyjaśnionego żargonu. Pisz do osoby, która widzi temat pierwszy raz.
- Nazwy własne produktów, funkcji, przycisków, kluczy YAML i poleceń zapisuj tak, jak w interfejsie lub dokumentacji.
- Ton: rzeczowy, w drugiej osobie ("otwórz", "zobacz"). Bez emoji.
- Kod, komendy i identyfikatory w znakach `` ` ``; bloki kodu z oznaczeniem języka.

**Zakazane kalki / zachowaj po angielsku** (PRZYKŁADY, nie lista zamknięta ani reguły egzaminu; ta sama zasada dotyczy każdego produktu):

| Źle (kalka) | Dobrze |
|---|---|
| Rejestr (registry), Repozytorium (repository), Artefakt (artifact), Warstwa (layer) | **registry**, **repository**, **artifact**, **layer** (glosa w nawiasie tylko przy pierwszym użyciu) |
| wykresy Helm | Helm charts |
| zaufanie do treści | content trust |
| prywatne punkty końcowe | private endpoints |
| wliczony magazyn | included storage |
| wypychanie i pobieranie (zamiast terminu, np. w nagłówku) | push i pull; polski czasownik tylko obok terminu: "wysyłasz image (push)" |
| węzły | nodes |
| adresowane treścią | content-addressable |
| polityki retencji, manifesty bez tagów | retention policies, untagged manifests |
| zadania wieloetapowe, zadania wyzwalane automatycznie (w nagłówkach) | multi-step tasks, triggered tasks |

**Gęstość: źle / dobrze** (PRZYKŁADY z próbnego tutoriala ACR, nie treść egzaminu):

| Źle (zbyt gęsty code-switching) | Dobrze |
|---|---|
| Gdy zrobisz push nowego image z istniejącym tagiem, tag przeskakuje na nowy image. | Wysyłasz nową wersję pod starym tagiem (push). Tag przeskakuje wtedy na nowy image, a stary zostaje bez etykiety. |
| (d) po drugim push tagu `stable` znajdź w `list-metadata` manifest bez tagów | (d) Wyślij image drugi raz z tagiem `stable`. Potem w wyniku `list-metadata` znajdź wpis, który nie ma już tagu (untagged manifest). |
| Stable tags tylko dla base images (łatki płyną przez base image triggers). | Stable tag (tag, który przeskakuje) zostaw dla base image. Gdy baza dostanie łatkę, trigger sam zbuduje nową wersję. |

## 1a. Głos nauczyciela

Cel: przekazać wiedzę prosto, jak najlepszy nauczyciel, a nie tłumaczyć tekst Learn. Obowiązkowe w częściach teorii (i w pliku luk).

1. **Najpierw konspekt pod ucznia, nie pod kolejność unitów.** Zanim napiszesz pierwszą sekcję, ułóż listę części i sekcji z punktu widzenia ucznia: co trzeba zrozumieć najpierw, co na czym się opiera, co jest krytyczne na egzaminie. Dopiero potem przypisz treść unitów do sekcji. Łączenie treści kilku unitów w jedną sekcję albo dzielenie jednego unitu na kilka sekcji jest pożądane, nie tylko dozwolone. Inwentarz (krok 7, kontrola tokenów w kroku 12) gwarantuje, że nic nie zginie, więc zmiana kolejności jest bezpieczna.
2. **Sekcja pojęciowa** (co to jest, jak działa): (1) po co - prawdziwy problem lub powód w 1-2 zdaniach; (2) idea zwykłymi słowami; (3) termin egzaminacyjny po angielsku (z glosą przy pierwszym użyciu); (4) malutki konkretny przykład; (5) `Zapamiętaj`. "Po co" nigdy nie powtarza nagłówka innymi słowami; gdy nie umiesz nazwać prawdziwego problemu, to zwykle nie jest sekcja pojęciowa, tylko lista kontrolna (pkt 3).
3. **Sekcja dobrych praktyk / lista kontrolna:** bez "Po co". Jedno zdanie wstępu, potem tabela "Rób / Nie rób / Dlaczego" albo numerowana lista z jednozdaniowym powodem przy każdym punkcie. Punkt, który powtarza wcześniejszą sekcję, zamień w odsyłacz (`patrz C1`).
4. **Listy korzyści i funkcji z Learn nie przepisuj** jako punktów "angielska etykieta - polski ogon" ("Consistent builds - jedno środowisko..."). Wybierz 1-3 rzeczy, które pomagają zrozumieć albo są na egzaminie, i opisz je zwykłymi zdaniami albo w małej tabeli "problem -> rozwiązanie". Angielską etykietę zostaw tylko, gdy to termin egzaminu albo nazwa w interfejsie. Punkty marketingowe połącz albo pomiń (w inwentarzu `pominięte - lista marketingowa lub promocyjna`), ale fakt, którego można się nauczyć (flaga, limit, platforma), zostaje - w zdaniu, nie jako etykieta.
5. **Analogia** z życia codziennego dla każdego nowego głównego pojęcia, jedna linia (np. registry = magazyn na image), ale tylko tam, gdzie naprawdę pomaga; nigdy dla ozdoby.
6. **Krótkie zdania, strona czynna, "ty".** Każdy krok procesu opisz jako "najpierw ... potem ... dlatego".
7. **Żadne zdanie nie istnieje tylko dlatego, że jest w Learn.** Zdania marketingowe i scenariuszowe Learn streść w jednej linii najwyżej.
8. **Po każdym nietrywialnym pojęciu** jedna linia `Zapamiętaj: ...` albo sygnał "(egzamin je lubi)".
9. **Nagłówki mogą mieszać języki**, byle nazwa angielska była pierwsza: "B2. Quick tasks (build na żądanie)".

**Test nauczyciela** (używa go self-check 8: przejdź każdą sekcję teorii, a co najmniej 3 losowe akapity przeczytaj na głos). Przepisz akapit, gdy choć jedna odpowiedź jest zła:

1. Czy ktoś bez doświadczenia zrozumie akapit bez otwierania Learn? (ma być: tak)
2. Czy każde kluczowe pojęcie ma przykład z życia albo z projektu? (tak)
3. Czy zdanie brzmi jak przetłumaczone z angielskiego (szyk słowo w słowo, kalki)? (nie)
4. Czy są zdania-wata (nic nie wnoszą, powtarzają nagłówek)? (nie)
5. Czy w każdym zdaniu jest najwyżej ok. 2 terminy angielskie (§1, "Gęstość")? (tak)

**Przykład 1: sekcja pojęciowa, źle / dobrze** (PRZYKŁAD ilustrujący styl, nie treść egzaminu)

Źle (styl tłumaczenia):

> Rejestr (registry) to kolekcja repozytoriów (repository). Repozytorium to kolekcja powiązanych obrazów. Artefakt (artifact) jest adresowany treścią i składa się z warstw (layer), które są deduplikowane.

Dobrze (styl nauczyciela):

> Budujesz aplikację w kontenerze i musisz gdzieś trzymać jej image, żeby serwery mogły go pobrać. Do tego służy **registry** (rejestr - magazyn na image, jak biblioteka na książki).
> Najpierw porządkujesz: w registry tworzysz **repository** (półka na jedną aplikację, np. `web-api`). Potem kładziesz na półkę kolejne wersje: każda wersja to **artifact** (np. image) z **tag** (etykieta, np. `v2`).
> Dlatego repository trzyma wiele wersji jednej aplikacji, a registry wiele aplikacji.
> Każdy artifact składa się z **layer** (warstwa - kawałek image). Registry zapisuje identyczny layer tylko raz, więc kolejna wersja zajmuje mało miejsca.
> Zapamiętaj: registry > repository > artifact. Egzamin je lubi.

**Przykład 2: lista korzyści z Learn (pkt 4)** (PRZYKŁAD na ACR Tasks, nie treść egzaminu)

Źle: `- Consistent builds - jedno środowisko, bez "works on my machine".` i `- No local Docker required - nie instalujesz Docker na stacji roboczej.`

Dobrze:

> Zamiast budować image na laptopie, wysyłasz kod do Azure i build powstaje tam. Co to rozwiązuje:
>
> | Problem | Rozwiązanie w ACR Tasks |
> |---|---|
> | "u mnie działa, u ciebie nie" | każdy build idzie w tym samym środowisku |
> | na komputerze nie ma Docker | nie musisz go instalować |
>
> Domyślnie powstaje image dla Linux/AMD64; inną platformę wybierasz flagą `--platform`.

**Przykład 3: sekcja dobrych praktyk (pkt 3)** (PRZYKŁAD na ACR, nie treść egzaminu)

Źle: `**Po co.** To lista kontrolna na koniec części C: jeśli każdy punkt umiesz uzasadnić, umiesz tagowanie.`

Dobrze:

> Trzy nawyki, które zbierają sekcje C1-C6:
>
> | Rób | Nie rób | Dlaczego |
> |---|---|---|
> | wdrażaj unique tag, np. `v1.2.0-build456` | `latest` na produkcji | każdy node dostaje ten sam image |
> | zablokuj wdrożony image (lock) | zostawiaj go do nadpisania | nikt go przypadkiem nie skasuje |
> | sprzątaj najpierw z `--dry-run` | `acr purge --untagged` na ślepo | ta flaga kasuje też stare tagi |

## 2. Środki dydaktyczne

- **Tabele** do porównań i list opcji (kolumny: co, kiedy, uwagi).
- **Drzewka ASCII** do hierarchii i zależności (blok kodu bez języka).
- **Kod z numerowanymi komentarzami** `(1)..(n)` w tej samej linii, a pod blokiem lista "Objaśnienie:" z tymi samymi numerami.
- **Wywołania "egzamin je lubi"**: w pliku luk blockquote `> **Egzamin je lubi:**` z krótką listą rzeczy, o które pytają na egzaminie (limity, wartości domyślne, pułapki w nazwach). W sekcjach tutoriala modułu wystarcza krótka fraza w tekście, np. "(egzamin je lubi)" w nagłówku lub zdaniu.
- **Eksperymenty "zepsuj to"**: w ćwiczeniach jedno zadanie celowo psuje konfigurację (usuń klucz, zmień wartość), a **Sprawdź** opisuje oczekiwany błąd. Uczy czytać komunikaty.
- **Przypis** jako `<sub>* ...</sub>` pod sekcją, gdy wyjątek zaśmieciłby główny wywód.

## 3. Znaczniki źródeł

Pierwsza linia pod każdym nagłówkiem `##` w częściach teorii i w pliku luk ma postać (w ćwiczeniach tylko gdy treść pochodzi spoza modułu; quiz i pytania kontrolne jej nie mają):

`_Źródło: <znacznik> [+ <znacznik>]_`

Znaczniki:

- `[unit <id>]` - jednostka (unit) modułu Microsoft Learn; `<id>` to prefiks pliku w `sources/<moduł>/` (np. `2`, `2b`).
- `[moduł kursu: <slug>]` - inny moduł tego samego kursu.
- `[spoza kursu, ale na egzaminie (domena N): <slug or URL>]` - temat z listy umiejętności egzaminu, którego żaden moduł kursu nie uczy.
- `[docs: <URL>]` - oficjalna dokumentacja produktu.
- `[autor]` - dodane przez autora tutoriala. Warianty: `[autor: test <data>]` (sprawdzone testem w podanym dniu), `[autor: zmierzone lokalnie]` (wynik z uruchomienia na lokalnym silniku lub emulatorze) i `[autor: niezweryfikowane]` (jeszcze nie sprawdzone).

Zasady umiejscowienia:

- Znacznik w linii pod nagłówkiem opisuje całą sekcję. Gdy sekcja miesza źródła, dodaj **znacznik w treści** na końcu jednego punktu listy lub akapitu (np. `... [unit 2]`).
- Każdy cytowany `[unit ...]` i `[docs: ...]` musi mieć zapisany plik w `sources/` (patrz sekcja 11).
- Informacje zmienne (wersje, limity) mają znacznik źródła przy samym zdaniu oraz datę (patrz "Pieczątka wersji").
- Nie wymyślaj nowych znaczników.
- **Legenda tylko tutaj.** Nagłówek tutoriala ma jedną linię: nazwy znaczników i odsyłacz do pełnej legendy (np. `Źródła: [unit] = Learn, [docs] = dokumentacja, [autor] = dodane przez autora; pełna legenda: plik startowy lub przewodnik stylu §3`). Nie kopiuj całej legendy do tutoriala.
- **Sekcja z jednego źródła.** Gdy cały materiał sekcji pochodzi z jednej jednostki, wystarcza linia `_Źródło:_`; nie powtarzaj znaczników w treści.
- **Twierdzenia autora.** Każde twierdzenie techniczne napisane z własnej wiedzy (limity, kolory, komunikaty błędów, numery wersji, nazwy opcji) sprawdź w dokumentacji produktu (fetch) i oznacz `[docs: URL]`. Gdy nie da się sprawdzić: `[autor: niezweryfikowane]`. Żadnych konkretów bez znacznika. Numery wersji i tagi użyte w przykładach (np. `@vN.M`) muszą istnieć: sprawdź stronę wydań lub tagów repozytorium (w pierwszym przebiegu w tutorialu znalazł się nieistniejący tag).

## 4. Formaty

### 4.1 Flaga błędu w materiale Microsoftu

Blockquote, dokładnie w tej postaci:

```
> **UWAGA - błąd w materiale Microsoftu** (unit <id>): <co podaje moduł> -> <co jest poprawne>. Źródło: <URL>.
```

Flagę wstaw w sekcji, której dotyczy błąd. Poprawna wartość musi mieć źródło w oficjalnej dokumentacji (nie z pamięci). Nie flaguj różnic stylu ani starych numerów wersji (to idzie do pieczątki wersji).

### 4.2 Quiz modułu

- Część quizu ma po jednej sekcji `##` na pytanie: nagłówek = treść pytania w skrócie.
- Pod nagłówkiem: `-> *<poprawna odpowiedź>*` i krótkie wyjaśnienie, potem **pułapki** (dlaczego pozostałe opcje są błędne).
- Gdy Learn **nie pokazuje** poprawnej odpowiedzi, odpowiedź jest wnioskowana z treści jednostek, a pytanie kończy marker:

`*(odpowiedź wnioskowana - Learn nie pokazuje odpowiedzi; uzasadnienie: unit <id>, sekcja <X>)*`

- Wariant krótszy (gdy pytań jest dużo): jedno zdanie pod nagłówkiem części quizu mówi, że odpowiedzi są wnioskowane, a przy każdym pytaniu zostaje krótki znacznik `*(odpowiedź wnioskowana: unit <id>, sekcja <X>)*`.
- Jeśli źródło pokazuje odpowiedź, marker pomijasz.
- Liczba pytań wynika ze źródła, nigdy z założenia.

### 4.3 Quiz autorski (gdy Learn nie udostępnia pytań)

- Tytuł części: `QUIZ (pytania autorskie - Learn nie udostępnia pytań modułu)`.
- Każde pytanie ma w linii źródła znacznik `[autor]`; format pytania jak w 4.2, ale bez markera wnioskowania (odpowiedź wynika z Twojej własnej sekcji teorii, wskaż ją przez ID sekcji).
- Pytania obejmują te same tematy, które objąłby quiz modułu: pojęcia, pułapki w nazwach, wartości domyślne.
- W raporcie dla użytkownika zaznacz, że quiz jest autorski.

### 4.4 Pytania kontrolne

- Tyle pytań, ile moduł naprawdę uczy (5-12); nigdy nie dopełniaj prawie identycznymi pytaniami. Każde to `##` z numerem części, treść pytania w nagłówku.
- Odpowiedź w `<details>`:

```
<details><summary>Odpowiedź</summary>

{krótka odpowiedź, 1-3 zdania}
</details>
```

- Linia pusta po `<summary>` jest obowiązkowa (inaczej Markdown nie wyrenderuje treści).
- Każda odpowiedź musi zgadzać się z teorią (klucze, liczby, limity sprawdź jawnie).
- Pytania "wymień N rzeczy" i "co się stanie, gdy..." sprawdzają zapamiętanie i rozumienie.

### 4.5 Odnośnik do rozwinięcia (cross-ref)

- W nagłówku ćwiczenia, w linii pod nim: `(rozwinięte w <plik> <§>)`, np. `(rozwinięte w {02-nazwa.md} Ćw. {2.4})`.
- W teorii: `(szczegóły: <plik> <§>)` lub `(patrz <ID sekcji>)`. Odnośnik wskazuje istniejącą sekcję, nigdy plik, którego jeszcze nie ma (wtedy podaj URL modułu).
- W tekście "moduł N" znaczy plik tutoriala `0N-*.md`; zapisz to jednym zdaniem w nagłówku pliku, jeśli używasz takich odwołań.

### 4.6 Pieczątka wersji

Dla numerów wersji, runtime'ów, SKU, wersji API i flag CLI:

```
> Wersje sprawdzone {RRRR-MM-DD} (źródło: {URL}, {URL}): {lista wersji}. {Co mówi moduł Microsoftu i dlaczego na egzaminie liczy się zasada}. Przed użyciem sprawdź {stronę wydań}.
```

Gdy nie da się sprawdzić, zamiast pieczątki wstaw ostrzeżenie: `> Niesprawdzone: {co} - zweryfikuj w {gdzie}.`

## 5. Blok ćwiczenia

Każde ćwiczenie ma ten sam układ (nazwa i kolejność pól są stałe, produkt jest dowolny):

1. `## I<n>. <tytuł>` i opcjonalnie w następnej linii cross-ref `(rozwinięte w <plik> <§>)`.
2. `**Gdzie / Plik:**` - ścieżka pliku (np. `.github/workflows/x.yml`, `main.bicep`) **albo** lokalizacja: ścieżka w portalu (`Portal: Resource groups -> + Create`), powłoka (`Cloud Shell (Bash)`), miejsce w interfejsie.
3. Pełny, uruchamialny kod **albo** numerowane kroki click-path. Żadnych "uzupełnij sam".
4. `**Koszt:**` - **obowiązkowe**, gdy ćwiczenie tworzy zasoby w chmurze lub płatne; w przeciwnym razie pomiń linię. Podaj, co kosztuje, rząd wielkości i jak go uniknąć.
5. `**Zadania:** (a)..` - zadania literowane, w tym co najmniej jeden eksperyment "zepsuj to".
6. `**Sprawdź:**` - po jednym oczekiwanym wyniku na każde zadanie, tą samą literą.
7. `**Sprzątanie:**` - **obowiązkowe**. Dla zasobów w chmurze prawdziwa procedura; gdy nic nie powstało: krótko `brak` (powód tylko, gdy nie jest oczywisty).

Reguły ogólne:

- Linia `Czas:` w nagłówku tutoriala jest szacunkiem opartym na czasach jednostek modułu i liczbie ćwiczeń, z dopiskiem "orientacyjnie"; nie zgaduj.
- Ćwiczenie nie odwołuje się do rzeczy z późniejszych części (żadnych odwołań "w przód").
- Moduł bez jednostki ćwiczeniowej: napisz ćwiczenia dopasowane do produktu (klikanie w portalu, CLI, ćwiczenie na papierze) ze znacznikami `[docs: URL]` + `[autor: niezweryfikowane]` (lub `[autor]`, gdy sprawdzone), z pełnym układem pól powyżej.
- Gdy lab podlinkowany z jednostki ćwiczenia nie zgadza się z tekstem jednostki, zachowaj oba, oznacz część z labu `[unit N]` i dodaj zwykły blockquote `> Uwaga o labie ...`. Formalnej flagi błędu (4.1) używaj tylko, gdy błędna jest sama treść Learn.
- Dopasuj narzędzie do produktu: dla produktów pliku konfiguracyjnego (YAML, Bicep) pełny plik; dla Azure CLI/PowerShell komendy z `--name` i grupą zasobów; dla portalu numerowane kliknięcia z dokładnymi nazwami przycisków.
- Zadania i weryfikacja nie zależą od wcześniejszego stanu sesji (nie zakładaj, że coś "zostało" z poprzedniej rozmowy; zakładaj tylko wcześniejsze ćwiczenia, które wymienisz w **Gdzie / Plik**).

### 5a. Lab Microsoftu jako ostatnie ćwiczenie

Gdy moduł ma jednostkę ćwiczeniową, **ostatnim ćwiczeniem jest zawsze pełny lab Microsoftu**. Ćwiczenia autora mogą być przed nim, ale go nie zastępują.

- Nagłówek `## I<n>. Lab Microsoftu krok po kroku: <temat>`, z linkiem do oryginału.
- Te same pliki startowe, skrypt wdrożeniowy i aplikacja; wszystkie zadania w tej samej kolejności, z całym kodem i wszystkimi zapytaniami. Kod wstawiaj skryptem `scripts/insert_lab.py`, nie przepisuj.
- Kod i aplikacje czytelnik uruchamia u siebie, usługi działają w chmurze; komendy dla PowerShell i Git Bash.
- Po polsku: po co jest krok, co robi kod, co powinno być widać, typowe problemy, sprzątanie, koszt wg SKU ze skryptu.
- Błąd w labie: blok "UWAGA" (4.1) i obok działająca wersja. Oryginału nie podmieniaj po cichu.
- Układ pól z początku tej sekcji zastępują kroki labu, ale **Koszt:** i sprzątanie zostają obowiązkowe.
- W `_inventory.md` każde zadanie labu to osobny wiersz z tokenem (`unit` = id z literą `b`, np. `7b`).

### Koszt i sprzątanie wg rodziny produktu

| Rodzina | **Koszt:** | **Sprzątanie:** |
|---|---|---|
| Chmura (CLI/portal: grupy zasobów, usługi) | Obowiązkowe: SKU, orientacyjna cena lub informacja o darmowym progu (free tier) i jego limit czasowy. | Jedna grupa zasobów na ćwiczenie i `az group delete --name {rg} --yes --no-wait` (lub odpowiednik w portalu: Resource groups -> grupa -> Delete resource group). Potwierdź usunięcie komendą sprawdzającą. |
| Kod i CI/CD (workflowy, repozytoria) | Podaj, czy repo jest publiczne czy prywatne i czy naliczane są minuty runnerów; osobno większe runnery (płatne) i jednostki płatne za magazyn. Bez kosztu: pomiń linię. | Usuń lub wyłącz workflow z harmonogramem, usuń utworzone issues, sekrety i zmienne, przywróć zmienione pliki, usuń repozytorium pomocnicze. |
| Lokalne / bez kosztów (papier, narzędzia lokalne, inne produkty) | Podaj każdy płatny element albo "brak kosztu - <powód>". | Cofnij każdą zmianę i usuń wszystko, co utworzyło ćwiczenie; gdy nic nie powstało: `brak - <powód>`. |

Dodatkowo:

- Dla chmury nazwij grupę zasobów po ćwiczeniu (`rg-{moduł}-i{n}`), żeby jedno polecenie sprzątało wszystko.
- Dla zasobów, które mogą kosztować mimo usunięcia grupy (np. usunięty-ale-odzyskiwalny magazyn kluczy), dopisz krok oczyszczenia.
- Informacje o darmowych progach i cenach mają pieczątkę wersji (4.6).

## 6. Standard pliku luk

Plik luk zbiera tematy z listy umiejętności egzaminu, których **żaden** moduł kursu nie uczy (orphany).

- Jedna sekcja `##` na temat, tytuł: `<NN>.<n> <temat> (domena N)`, gdzie `<NN>` to numer pliku luk, a `<n>` kolejny numer sekcji.
- Pierwsza linia: `_Źródło: [docs: <URL>] [+ ...]_`.
- Treść: pełne, proste wyjaśnienie po polsku: co to jest, po co, jak się tego używa, minimalny przykład (jeśli ma sens) i wywołanie "egzamin je lubi".
- Każda cytowana strona dokumentacji ma wpis w `sources/_gaps/<temat-slug>.md` (format w sekcji 11: cytowany fragment, URL, data pobrania; nie cała strona). Strony pobrane tylko po to, by uzupełnić sekcję modułu, idą tak samo do `sources/_docs/<slug>.md`.
- Numeracja `<NN>.<n>`: NN = numer pliku luk. Domyślna nazwa pliku: `99-luki-egzaminu.md`; gdy w projekcie jest już plik `*luki-egzaminu*.md`, użyj go i kontynuuj jego numerację. Gdy nie ma orphanów, nie twórz pliku (ani pustego, ani szkieletu); w skill-map wpisz "n/a - no orphans".
- Temat, którego nie uczy żaden moduł kursu, a uczy powiązany moduł Learn spoza kursu, jest nadal orphanem: opisz go w pliku luk ze znacznikiem `[spoza kursu, ale na egzaminie (domena N): <moduł>]`.
- Nowe sekcje wstawiasz **przed** `## Samoocena` i kontynuujesz istniejącą numerację.
- Temat należy albo do pliku luk, albo do tutoriala modułu, nigdy do obu. Gdy temat dostaje właściciela-moduł, zgłoś to w raporcie i nie kasuj istniejącej sekcji.
- Plik kończy się sekcją `## Samoocena`.

## 7. Format inwentarza

Plik `sources/<moduł>/_inventory.md`: front matter, a potem jedna tabela.

```
---
module: "{tytuł modułu} ({slug}) - {URL modułu}"
built: {RRRR-MM-DD}
tutorial: {ścieżka pliku tutoriala}
---

| unit | typ | element | token | gdzie w tutorialu |
|---|---|---|---|---|
| {id-jednostki} | {definicja|lista|tabela|kod|uwaga|nagłówek} | {co to za element} | {charakterystyczny token} | {§ID, np. §A1} |
```

- Jeden wiersz na każdy element jednostki: nagłówek H2/H3, listę, tabelę, przykład kodu, definicję, uwagę lub ostrzeżenie.
- Tabela powstaje w kroku 7 z kolumną "gdzie w tutorialu" ustawioną na `DO USTALENIA`; ID sekcji projektujesz w krokach 9-11, a kolumnę uzupełniasz w kroku 12. Na końcu nie może zostać ani `DO USTALENIA`, ani `DO DODANIA`.
- Kolumna "gdzie w tutorialu" ma ID sekcji (`§A1`, kilka po przecinku) albo `pominięte - <powód>`. Pusty wiersz jest błędem.
- Dozwolone powody `pominięte`: nawigacja, obrazy, wymagania wstępne, duplikat, lista marketingowa lub promocyjna, podpowiedzi narzędzi w stylu "Explore with Copilot" (i podobne). Nigdy treść, której można się nauczyć.
- Kolumna `token` (krok 7): jeden charakterystyczny ciąg z elementu (identyfikator z kodu, liczba albo krótka cytowana fraza), który tutorial musi zawierać, jeśli element jest pokryty. Dla elementów bez takiego ciągu (np. nagłówek) wpisz `-`.
- **Kontrola integralności (krok 12).** Dla każdego wiersza oznaczonego jako pokryty wyszukaj `token` w tutorialu (grep) i potwierdź, że występuje w sekcji z kolumny "gdzie w tutorialu". Wiersz, w którym tokena brak, wraca do `DO DODANIA` i jest naprawiany. Powód: w pierwszym przebiegu fałszywie "pokryty" wiersz przeżył, bo ten sam model budował i odhaczał inwentarz.
- Elementy nieuczone w module, a dodane dopiero w tutorialu, nie trafiają do inwentarza (to nie jest treść modułu).

## 8. Format mapy umiejętności i dowód własności

Plik `sources/_exam/skill-map.md` (pisze go tylko skill; to cache przydziału "moduł czy luka" i **jedyne źródło** tabeli pokrycia, patrz sekcja 9):

```
---
exam: {kod egzaminu}
study_guide: {URL}
as_of: {data listy umiejętności, np. RRRR-MM-DD}
built: {RRRR-MM-DD}
---

| umiejętność (study guide) | domena | właściciel (moduł kursu lub "luka") | dowód | data |
|---|---|---|---|---|
| {nazwa umiejętności} | {N} | {slug modułu | luka} | {poziom dowodu + miejsce} | {RRRR-MM-DD} |
```

- Przebuduj plik tylko, gdy zmieni się data listy umiejętności (`as_of`); do tego czasu używaj go bez zmian.
- Punkt study guide bywa złożony: umiejętność uczoną częściowo zapisz jako `moduł X / luka` z dowodem dla każdej części.
- Umiejętność bez właściciela-modułu to orphan i idzie do pliku luk. Temat uczony w dwóch modułach jest w porządku; temat bez dopasowania to orphan.
- **Dowód w dwóch etapach** (bez pobierania wszystkich jednostek wszystkich modułów):
  1. *Kandydaci:* dla każdej umiejętności 1-3 terminy kluczowe i `microsoft_docs_search` (brak filtra URL: wyniki filtruj sam po prefiksie URL modułów kursu); wynik to lista modułów-kandydatów.
  2. *Potwierdzenie:* pobierz (learn-cli fetch) tylko jednostki modułów-kandydatów i sprawdź, że termin naprawdę w nich występuje. Dla modułu bieżącego użyj zapisanych jednostek.
- Poziom dowodu w kolumnie `dowód` (dokładnie jedna z form):
  - `potwierdzone w jednostce X` - termin znaleziony w pobranym tekście jednostki;
  - `kandydat z wyszukiwarki (niepotwierdzone)` - tylko wynik wyszukiwania; dopuszczalny w dużych kursach po zgodzie użytkownika (w przebiegu bez pytań domyślnie dozwolony), zawsze zapisany jako niepotwierdzony;
  - `tytuł modułu - dowód słaby` - tylko tytuł lub cele modułu;
  - `brak dowodu -> orphan`.
  Nigdy nie oznaczaj umiejętności jako uczonej w module wyłącznie na podstawie tytułu modułu bez zapisu `tytuł modułu - dowód słaby`.
- Oczekiwany koszt: kilka wyszukiwań na umiejętność i kilka pobrań na modułu-kandydata, zamiast pobierania wszystkich jednostek wszystkich modułów.

## 9. Pokrycie egzaminu (tabela w części "Co dalej")

Tabela z kolumnami: `Umiejętność (study guide) | Domena | Status | Gdzie`.

- **Tabela jest generowana z `skill-map.md`**, nie utrzymywana osobno: skopiuj wiersze umiejętności, których właścicielem jest ten moduł albo które wskazują gdzie indziej (inny moduł, luka). Przy zmianie przydziału zmienia się mapa, a tabela jest tylko jej widokiem.

- Status: `uczone tutaj`, `uczone w module N`, `luka kursu, opisana osobno`, `tu tylko wzmianka`.
- Kolumna "Gdzie": plik i sekcja (`<plik> §<ID>`) albo URL modułu, gdy pliku jeszcze nie ma.
- Pod tabelą: akapit "Uczciwie o egzaminie" - co ten moduł pokrywa, czego nie, co jeszcze trzeba przerobić.

## 10. Nazwy plików i zgodność z Obsidianem

- Tutorial: `NN-<slug-modułu>.md` (NN = pozycja modułu w kursie; 00 zarezerwowane na plik startowy). Plik luk: `99-luki-egzaminu.md` (lub istniejący `*luki-egzaminu*.md`).
- Źródła: `sources/<slug-modułu>/<unit-id>-<slug>.md` (tak wszędzie: kroki, szablon, znaczniki), inwentarz `sources/<slug-modułu>/_inventory.md`, luki `sources/_gaps/<temat-slug>.md`, dokumentacja uzupełniająca moduł `sources/_docs/<slug>.md`, mapa `sources/_exam/skill-map.md`, pliki pomocnicze (surowy JSON, tymczasowe) `sources/_exam/raw/` - nigdy poza katalogiem wyjściowym.
- Same małe litery, myślniki, bez polskich znaków i spacji w nazwach plików.
- Tylko zwykły Markdown plus `<details>`/`<summary>` i `<sub>`. Bez wtyczek, bez makr, bez składni specyficznej dla jednego edytora, bez diagramów w obcym formacie (rysuj ASCII).
- Nagłówki: `#` = CZĘŚĆ (wielkimi literami, litera i myślnik), `##` = sekcje z ID (`A1.`). Kolejność nigdy nie przeskakuje (A1, A2, A3; nie `A1b`).
- Pliki odsyłają do siebie po nazwie pliku i ID sekcji w znakach `` ` ``.

## 11. Format pliku źródłowego (`sources/`)

Każda zapisana jednostka lub strona dokumentacji zaczyna się od front matter:

```
---
source_url: {pełny URL}
fetched: {RRRR-MM-DD}
tool: {microsoft_docs_fetch | learn-cli | WebFetch | curl}
module: "{tytuł modułu} ({slug})"
unit: "{id-jednostki} - {tytuł jednostki}"
---
```

- Dla jednostki, której nie dało się pobrać (np. interaktywny quiz): `status: not-fetchable` w front matter i krótka notka w treści.
- Dla stron dokumentacji w `sources/_gaps/` i `sources/_docs/` pole `module` zastępuje `topic: "{temat}"`.
- **Jednostki modułu Learn** (`sources/<moduł>/`): treść pod front matter to wierna kopia pobranej strony (nie streszczenie).
- **Strony `_gaps` i `_docs`:** zapisz tylko cytowany fragment (tekst odpowiedniej sekcji), URL i datę pobrania (`fetched`), nie całą stronę. Fragment ma wystarczyć do sprawdzenia cytowanych faktów.
- **Kolejność narzędzi zapisu.** (1) `npx @microsoft/learn-cli fetch <url>` przekierowane do pliku (wierna kopia), jeśli narzędzie jest dostępne (`npx` bywa zablokowany albo niedostępny); (2) w przeciwnym razie `microsoft_docs_fetch` plus Write: to nie jest wierna kopia (MCP może skracać i przekształcać treść), więc wpisz `tool: microsoft_docs_fetch` i wspomnij o tym w raporcie. Dla docs.github.com i README z GitHuba użyj `curl`, jeśli jest dozwolony (API artykułu dokumentacji lub raw.githubusercontent.com), bo WebFetch streszcza treść; w przeciwnym razie WebFetch z `tool: WebFetch`. Wartość `tool:` zawsze odpowiada użytej metodzie.

## 12. Kontrola mechaniczna (krok 12)

Uruchom po napisaniu tutoriala (`T` = plik tutoriala, `<out>` = katalog wyjściowy).

Najpierw `python <katalog skilla>/scripts/check_tutorial.py <out> <out>/sources/<moduł>/_inventory.md`: sprawdza tokeny inwentarza, bloki kodu, `<details>`, pozostałości, kompilację bloków Python i to, czy lab jest ostatnim ćwiczeniem. Ręcznie zostaje reszta (i całość, gdy Pythona brak):

- bloki kodu zbalansowane: liczba linii zaczynających się od trzech odwrotnych apostrofów w `T` jest parzysta (`grep -c '^ *```' T`);
- `<details>` i `</details>` występują tyle samo razy (`grep -c '<details>' T` i `grep -c '</details>' T`);
- brak pozostałości: `grep -nE 'DO USTALENIA|DO DODANIA|TODO|<!--' T` nic nie zwraca (to samo dla `_inventory.md` i pliku luk);
- każdy cytowany `[unit <id>]` ma plik `<out>/sources/<moduł>/<id>-*.md`, a każdy `[docs: URL]` wpis w `sources/_docs` lub `sources/_gaps`;
- wersje i tagi w przykładach zgadzają się z pieczątką wersji (4.6): `grep -nE '@v?[0-9]' T` i porównanie z pieczątką;
- kontrola tokenów inwentarza (sekcja 7);
- nic nie zapisano poza `<out>`: wszystkie pliki zmienione w tym przebiegu leżą w `<out>` (w tym pliki tymczasowe).
