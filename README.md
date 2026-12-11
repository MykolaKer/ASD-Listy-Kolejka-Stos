# Listy wiązane, kolejka FIFO i stos LIFO

Projekt z przedmiotu **Algorytmy i struktury danych – ćwiczenie 9 i 10**.

## Opis projektu

Celem projektu jest implementacja czterech rodzajów list wiązanych, kolejki FIFO oraz stosu LIFO w języku Python. Do obsługi struktur przygotowano aplikację okienkową w Tkinterze, która pozwala wykonywać operacje i obserwować połączenia między węzłami.

Elementy list przechowywane są w obiektach klasy `Node`. Zwykła lista Pythona nie służy jako główny magazyn danych – jest wykorzystywana jedynie do zwracania wartości przez metody `to_list()` i `to_list_reverse()` oraz do ich prezentacji w aplikacji.

## Wymagania

- Python 3 (projekt sprawdzono w wersji 3.13.5).
- Biblioteka Tkinter, dostępna w standardowej dystrybucji Pythona.
- Środowisko graficzne do uruchomienia aplikacji okienkowej.

Projekt nie wymaga instalowania dodatkowych pakietów przez `pip`. Dostępność Tkintera można sprawdzić poleceniem `python -m tkinter`. W niektórych dystrybucjach Linuksa może być konieczne zainstalowanie pakietu `python3-tk`.

## Uruchomienie

1. Pobierz pliki projektu z repozytorium lub sklonuj repozytorium za pomocą Git.
2. Otwórz terminal w katalogu zawierającym pliki `structures.py` i `gui.py`.
3. Uruchom aplikację poleceniem:

   ```bash
   python gui.py
   ```

   Jeżeli system używa polecenia `python3` lub `py`, można odpowiednio wykonać `python3 gui.py` lub `py gui.py`.

Aby uruchomić prosty przykład działania listy jednokierunkowej w konsoli, wykonaj:

```bash
python structures.py
```

Oczekiwany wynik przykładu:

```text
[1, 4, 9]
9
None
3
```

## Struktura projektu

```text
.
├── structures.py   # Klasy węzłów i struktur danych
├── gui.py          # Interfejs graficzny w Tkinterze
└── README.md       # Dokumentacja projektu
```

## Zaimplementowane klasy

| Klasa | Opis |
| --- | --- |
| `Node` | Węzeł przechowujący wartość oraz odwołania `next_node` i `previous_node`. |
| `SinglyLinkedList` | Lista jednokierunkowa. Ostatni węzeł wskazuje na `None`. |
| `DoublyLinkedList` | Lista dwukierunkowa umożliwiająca przechodzenie w przód i wstecz. |
| `CircularSinglyLinkedList` | Lista cykliczna jednokierunkowa. Ostatni węzeł wskazuje na pierwszy. |
| `CircularDoublyLinkedList` | Lista cykliczna dwukierunkowa. Pierwszy i ostatni węzeł są połączone w obu kierunkach. |
| `QueueFIFO` | Kolejka, w której pierwszy dodany element jest pobierany jako pierwszy (First In, First Out). |
| `StackLIFO` | Stos, w którym ostatni dodany element jest pobierany jako pierwszy (Last In, First Out). |

## Dziedziczenie i ponowne wykorzystanie kodu

Hierarchia klas list:

```text
SinglyLinkedList
├── DoublyLinkedList
│   └── CircularDoublyLinkedList
└── CircularSinglyLinkedList
```

Klasa `Node` jest osobną klasą wykorzystywaną przez wszystkie listy. Klasa bazowa `SinglyLinkedList` przechowuje odwołania `head`, `tail` oraz licznik `_size`.

- `DoublyLinkedList` dziedziczy konstruktor, metody `find()`, `to_list()` i `count_elements()`. Metody dodawania i usuwania zostały przedefiniowane, aby aktualizować również połączenia `previous_node`. Dodano metodę `to_list_reverse()`.
- `CircularSinglyLinkedList` wykorzystuje metody dodawania z klasy bazowej przez `super()`, a następnie łączy ostatni węzeł z pierwszym. Metody usuwania, wyszukiwania i odczytu dostosowano do budowy cyklicznej. Konstruktor i `count_elements()` pozostają odziedziczone.
- `CircularDoublyLinkedList` dziedziczy po `DoublyLinkedList`. Przy dodawaniu i usuwaniu elementów na początku lub końcu korzysta z metod klasy nadrzędnej, a metoda `_link_ends()` przywraca oba połączenia cykliczne. Metody `find()`, `remove_value()`, `to_list()` i `to_list_reverse()` dostosowano do listy cyklicznej. Konstruktor i licznik są odziedziczone.

W listach cyklicznych wyszukiwanie i odczyt wartości ograniczono do `_size` elementów. Dzięki temu przejście kończy się po jednym pełnym obiegu.

Klasy `QueueFIFO` oraz `StackLIFO` nie dziedziczą po klasach list. Każda z nich przechowuje własny obiekt `SinglyLinkedList` w polu `_list` i korzysta z jego metod (kompozycja).


## Dostępne operacje

### Listy wiązane

| Metoda | Działanie |
| --- | --- |
| `add_at_beginning(value)` | Dodaje element na początku listy. |
| `add_at_end(value)` | Dodaje element na końcu listy. |
| `remove_from_beginning()` | Usuwa i zwraca wartość pierwszego elementu. |
| `remove_from_end()` | Usuwa i zwraca wartość ostatniego elementu. |
| `remove_value(value)` | Usuwa i zwraca pierwsze wystąpienie podanej wartości. |
| `find(value)` | Zwraca pierwszy pasujący węzeł (`Node`). |
| `to_list()` | Zwraca wartości w kolejności od początku do końca. |
| `count_elements()` | Zwraca aktualną liczbę elementów. |
| `to_list_reverse()` | Zwraca wartości od końca do początku; dostępna w listach dwukierunkowych. |

Metody usuwania i wyszukiwania zwracają `None`, jeżeli lista jest pusta lub podana wartość nie występuje.

### Kolejka FIFO

- `enqueue(value)` – dodaje element na końcu kolejki.
- `dequeue()` – usuwa i zwraca pierwszy element.
- `peek()` – zwraca pierwszy element bez jego usuwania.

### Stos LIFO

- `push(value)` – dodaje element na początku stosu (na jego wierzchołku).
- `pop()` – usuwa i zwraca element z wierzchołka stosu.

Kolejka i stos udostępniają także metody `to_list()` oraz `count_elements()`. Metody `dequeue()`, `peek()` i `pop()` zwracają `None`, gdy struktura jest pusta.

## Obsługa aplikacji

Po uruchomieniu programu należy wybrać jedną z sześciu struktur z listy rozwijanej. W zależności od wyboru aplikacja wyświetla odpowiednie przyciski. W przypadku dodawania, wyszukiwania lub usuwania określonej wartości należy wpisać liczbę całkowitą w polu tekstowym.

Aplikacja przedstawia węzły jako prostokąty, a połączenia między nimi jako strzałki. W listach dwukierunkowych widoczne są strzałki w obu kierunkach, natomiast w listach cyklicznych rysowane są dodatkowe połączenia między końcem a początkiem listy.

## Testy

Poniższe przypadki sprawdzono na dostarczonym kodzie podczas dodatkowej weryfikacji z pomocą ChatGPT. Testy konsolowe wykonano na klasach z `structures.py`, a działanie GUI sprawdzono programowo w środowisku graficznym Xvfb. Każdy przypadek rozpoczyna się od nowej, pustej struktury, chyba że podano inaczej.

| Nr | Przypadek | Wykonane operacje i oczekiwany wynik | Wynik |
| --- | --- | --- | --- |
| 1 | Puste listy | Usuwanie z początku i końca, `remove_value(99)` oraz `find(99)` zwracają `None`. | OK |
| 2 | Jeden węzeł | Dodanie `4` i usunięcie go z początku lub końca. Po usunięciu `head = None`, `tail = None`, licznik wynosi `0`. | OK |
| 3 | Kilka elementów | Dodanie na końcu `4`, `9`, `2`. Wynik `to_list()` to `[4, 9, 2]`, licznik wynosi `3`. | OK |
| 4 | Duplikaty | Dodanie `[4, 9, 4, 2]`, wyszukanie `4` i wykonanie `remove_value(4)`. Usunięte zostaje pierwsze wystąpienie; pozostaje `[9, 4, 2]`. | OK |
| 5 | Odczyt wstecz | Dla list dwukierunkowych o zawartości `[4, 9, 2]` metoda `to_list_reverse()` zwraca `[2, 9, 4]`. | OK |
| 6 | Listy cykliczne | Dodanie `4`, `9`, `2`, sprawdzenie połączeń cyklicznych i wyszukanie `99`. Wyszukiwanie zwraca `None`, a odczyt kończy się po jednym obiegu. | OK |
| 7 | Kolejka FIFO | `enqueue(4)`, `enqueue(9)`, `enqueue(2)`. `peek()` zwraca `4` bez usuwania. Cztery wywołania `dequeue()` zwracają `4`, `9`, `2`, `None`. | OK |
| 8 | Stos LIFO | `push(4)`, `push(9)`, `push(2)`. Cztery wywołania `pop()` zwracają `2`, `9`, `4`, `None`. | OK |
| 9 | Niepoprawny wpis w GUI | Wpisanie `abc` i próba dodania elementu w każdej z sześciu struktur. Pojawia się komunikat o błędzie, a licznik pozostaje równy `0`. | OK |
| 10 | Operacje w GUI | Przełączenie między sześcioma strukturami, dodawanie wartości oraz wyszukiwanie i usuwanie w listach, `peek()` i `dequeue()` w kolejce oraz `pop()` na stosie. Sprawdzono stan struktur po operacjach. | OK |

## Wykorzystanie narzędzi AI

Podczas pracy nad projektem korzystałem z narzędzi Claude (Anthropic) oraz ChatGPT (OpenAI). Zakres ich wykorzystania był różny w zależności od części projektu.

### Aplikacja okienkowa (`gui.py`)

Kod interfejsu graficznego został w całości wygenerowany przez Claude'a. Treść ćwiczenia dopuszcza korzystanie z AI przy projektowaniu wyglądu i obsługi okna aplikacji.

Rozumiem sposób działania interfejsu. Przyciski wywołują odpowiednie metody klas przez `getattr(structure, method_name)(*args)`. Po wykonaniu operacji metoda `refresh()` pobiera aktualne wartości przez `to_list()` i ponownie rysuje strukturę na obszarze `Canvas`.

### Testowanie i dokumentacja

Claude pomagał w przygotowaniu skryptów testowych uruchamianych po kolejnych etapach pracy. ChatGPT wykorzystałem do dodatkowego przeglądu kodu, weryfikacji zgodności z treścią zadania, wykonania dodatkowych testów oraz opracowania pliku `README.md`.

Powyższy opis rozróżnia kod napisany przeze mnie, przykłady otrzymane od AI oraz kod wygenerowany przez AI. Nie ograniczam opisu wykorzystania tych narzędzi wyłącznie do interfejsu graficznego, ponieważ pomoc dotyczyła również części związanej ze strukturami danych.
