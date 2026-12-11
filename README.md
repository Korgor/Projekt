**Zaimplementowane struktury**

1. Lista jednokierunkowa - SinglyLinkedList
2. Lista dwukierunkowa - DoublyLinkedList 
3. Lista cykliczna jednokierunkowa - CircularSinglyLinkedList
4. Lista cykliczna dwukierunkowa - CircularDoublyLinkedList
5. Kolejka FIFO - QueueFIFO
6. Stos LIFO - StackLIFO

**Wymagania i uruchomienie**
- Dowolny program obsługujący uruchamianie plików Python np. PyCharm, VS Code itp.
- Plik main.py odpala GUI
- Wersja Python 3

**Opis Testów**
Testy można zobaczyć w pliku Projekt.py na końcu
1. Lista i duplikaty
Najpierw sprawdzane jest usuwanie z pustej listy zwraca none.
Usuwamy z listy 4 w której są dwie 4 usunieta zostaje tylko pierwsza
2. Cykl
Do listy cyklicznej dodane sa elementy szukamy wartosci 99 która nie istnieje
zwraca none pozniej wypisywana jest lista normalnie i odwrotnie test sprawdza czy
przechodzenie po cyklu konczy sie poprawnie i nie wpada w nieskonczona petle
3. Kolejka FIFO i stos LIFO
Do kolejki i stosu dodane sa te same elementy [4,9,2] a nastepnie wykonywane sa 4 operacje pobrania
FIFO zwraca 4,9,2,None  natomiast LIFO zwraca 2,9,4,None

**Wykorzystanie narzędzi AI**
W projekcie został wykorzystany Gemini stworzył całe GUI plik main.py
