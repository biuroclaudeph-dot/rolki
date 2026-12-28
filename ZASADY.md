# Rolki z wystąpieniami Janusza Kowalskiego (TikTok, Metricool, marka 9069491)

Prywatne, nieoficjalne konto fanowskie. Dwie rolki dziennie: 7:00 i 20:00 czasu polskiego. Publikacja bez akceptacji właściciela.

## Wybór
- Tylko Janusz Kowalski (poseł nr 180), tylko sala Sejmu, wystąpienia od 1 stycznia 2026.
- Polityka i emocje, mocne zdania, spory. Nie nudne i techniczne. Żadnych tematów nie omijamy.
- Wyjątek: nie robić rolek o śmierci lub tragedii osób prywatnych ani obwiniających kogoś o czyjąś śmierć.
- Dwie rolki jednego dnia z różnych wystąpień, najlepiej na różne tematy. Z długiego wystąpienia można zrobić kilka rolek z różnych fragmentów.
- Fragment 20-40 s, ciągły, bez wycinania w środku, z pełną myślą. Sens nie może się zmienić przez wyrwanie z kontekstu.

## Montaż
- Hook na początku: 2-5 s najlepszego zdania z tego samego fragmentu, od pełnego początku zdania.
- Kadr 9:16 na cały ekran. Zmiana kadru co 2-3,5 s, NIGDY szybciej niż 1,8 s. Zoom na przemian 1.0-1.05 i 1.25-1.35.
- Napisy: białe wielkie litery na wyraźnym, prawie czarnym, zaokrąglonym tle (styl jest w montaz.py, nie zmieniać), 2-5 słów, zgodne z tym, co SŁYCHAĆ (stenogram tylko pomaga z nazwiskami i pisownią).
- Belki czerwone, ok. 3,5-4 s każda: start "NAPISZ KOMENTARZ 💬 I UDOSTĘPNIJ 🔄", środek "ZGADZASZ SIĘ? ZOSTAW LAJKA ❤️", dalej "PODAJ DALEJ 🔄", koniec "A TY CO MYŚLISZ? KOMENTUJ 💬".
- Bez muzyki. Na obrazie bez nazwiska i daty, tylko malutkie "źródło: Sejm".
- Nie używać miejsc, gdzie telewizja sejmowa pokazuje pasek z nazwiskiem (zwykle ok. 5-10 s po starcie). Nie wstawiać ujęć z innego momentu.

## Opis
- Bardzo krótko: 3-7 słów, same słowa kluczowe pod wyszukiwanie, bez hashtagów, np. "Tusk, zwolnienia i święta – mocne słowa w Sejmie". Nie trzeba za każdym razem pisać nazwiska posła. Informacja o koncie fanowskim jest w bio, źródło na filmie.
- Zarzuty tylko jako słowa posła, nigdy jako fakt od nas.
- Tytuł TikTok: krótki, do 60 znaków, jeśli zarzut to w cudzysłowie. Pierwszy komentarz: "Zgadzasz się? Napisz TAK albo NIE 👇 i podaj dalej!"

## Narzędzia
1. `python3 narzedzia/lista.py 700` - niewykorzystane wystąpienia z treścią.
2. `python3 narzedzia/pobierz.py DATA NUM KATALOG` - film, stenogram, słowa z czasami, przeglad.jpg (klatka co 4 s).
3. Napisz KATALOG/plan.json (wzór: narzedzia/przyklad_plan.json). Czas napisu ok. 0,04 s przed słowem. Pierwszy napis hooka musi mieć czas nie późniejszy niż początek hooka. Ujęcia, na których nie ma posła: "kadr": [[od,do,x]].
4. `python3 narzedzia/montaz.py KATALOG s` i obejrzyj podglad.jpg; potem `v` daje rolka.mp4.
5. `narzedzia/wrzuc.sh KATALOG/rolka.mp4 DATA_NUM_NR.mp4` - publiczny link dla Metricool.
6. Dopisz rolkę do uzyte.json i wypchnij na main.
Wymaga: pip install --break-system-packages faster-whisper
