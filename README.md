# KapiKluska — generator filmu prezentacyjnego

Repozytorium buduje film MP4 Full HD z polskim lektorem Piper, autorskimi infografikami i napisami SRT.

## Generowanie
1. Otwórz **Actions → Render KapiKluska video**.
2. Wybierz **Run workflow**.
3. Po zakończeniu pobierz MP4 i SRT z sekcji **Releases** (tag \`video-<numer-run>\`).

Workflow uruchamia się również po zmianie generatora na gałęzi \`main\`.

## Co zmieniono
- Usunięto eSpeak NG; używany jest polski męski głos Piper \`pl_PL-bass-high\` (model high).
- Narrację napisano od nowa: krótsze zdania, naturalniejszy szyk, rozwinięte skróty i ostrożniejsze twierdzenia.
- Lektor przechodzi mastering: korekcja pasma, kompresja dynamiki i normalizacja głośności. Pauzy między frazami są dłuższe, a tempo narracji spokojniejsze.
- Film otrzymuje autorską, proceduralnie generowaną ścieżkę ambientową, automatycznie ściszaną podczas wypowiedzi lektora.
- Zdania są syntetyzowane osobno, a napisy otrzymują czasy na podstawie długości rzeczywistych plików audio.
- Każdy rozdział ma własną infografikę: magazyn, aplikacja i panel, kanały danych, walidacja, sektory, tracking, synchronizacja i podsumowanie.
- Napisy są wypalane w MP4 i publikowane osobno jako SRT. Render końcowy używa wolniejszego, jakościowego presetu H.264.

## Uczciwe ograniczenia
Głos Piper pozostaje syntezą mowy, nie nagraniem aktora głosowego. Korekcja, kompresja, pauzy i muzyka poprawiają odbiór, ale nie zastąpią ekspresyjnej interpretacji profesjonalnego lektora. To stylizowana prezentacja biznesowa z filmowym udźwiękowieniem, a nie pełny hollywoodzki dubbing. Wizualizacje są autorskimi infografikami objaśniającymi przepływ pracy — nie są zrzutami ekranu rzeczywistej aplikacji. Film nie stanowi niezależnego audytu funkcji produktu. Funkcje, integracje i zachowanie offline należy potwierdzić testami aplikacji przed prezentacją inwestorom.
