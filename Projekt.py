class Node:
    def __init__(self, value):
        self.value = value #zapisuje liczbe wewnatrz wezla
        self.next_node = None #ustawia nastepny jako pusty
        self.previous_node = None #ustawia poprzedni jako pusty


class SinglyLinkedList:
    def __init__(self):
        self.head = None #poczatek listy jest pusty
        self.tail = None #koniec listy jest pusty
        self.size = 0

    def add_at_beginning(self, value):
        nowy = Node(value)
        if self.head is None: #jesli lista jest pusta nowy wezel staje sie poczatkiem i koncem
            self.head = nowy
            self.tail = nowy
        else: #w innym wypadku nowy wezel staje sie poczatkiem listy
            nowy.next_node = self.head
            self.head = nowy
        self.size = self.size + 1 #zwiekszamy licznik o 1

    def add_at_end(self, value):
        nowy = Node(value)
        if self.head is None:
            self.head = nowy
            self.tail = nowy
        else:
            self.tail.next_node = nowy
            self.tail = nowy
        self.size = self.size + 1
        #tak samo jak w dodawaniu na poczatek tylko w else wezel staje sie koncem listy

    def remove_from_beginning(self):
        if self.head is None: #jesli jest pusta nie ma co usunac
            return None
        wynik = self.head.value #zapamietujemy wartosc usuwanego elementu
        if self.size == 1: #jesli w liscie jest jeden element poczatek i koniec staje sie pusty
            self.head = None
            self.tail = None
        else: #w innym wypadku nowym poczatkiem staje sie kolejny element
            self.head = self.head.next_node
        self.size = self.size - 1
        return wynik #zwracamy usunieta wartosc

    def remove_from_end(self):
        if self.head is None:
            return None
        wynik = self.tail.value
        if self.size == 1:
            self.head = None
            self.tail = None
            self.size = self.size - 1
            return wynik
        obecny = self.head
        while obecny.next_node != self.tail:
            obecny = obecny.next_node
        obecny.next_node = None
        self.tail = obecny
        self.size = self.size - 1
        return wynik
        #przechodzimy przez liste by znalezc przedostatni element przesuwamy dopoki nastepny
        #nie bedzie ostatnim elementem odlacza stary ogon i przeostatni element staje sie ostatnim

    def remove_value(self, value):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning() #jesli szukana wartosc jest na poczatku usuwa ja
        poprzedni = self.head #zapamietujemy poprzedni
        obecny = self.head.next_node #zapamietujemy aktualny
        for i in range(self.size - 1):
            if obecny.value == value:
                poprzedni.next_node = obecny.next_node
                if obecny == self.tail:
                    self.tail = poprzedni
                self.size = self.size - 1
                return obecny.value
            poprzedni = obecny
            obecny = obecny.next_node
        #przechodzi po elementach listy sprawdza czy aktualny ma szukana wartosc omijamy usuwany element
        #laczac poprzedni z nastepnym jesli usuwany element byl na koncu listy nowym koncem staje sie poprzedni
        #i przesuwamy wskazniki poprzedniego i aktualnego dalej
        return None #jesli nie znaleziono szukanej zwraca none

    def find(self, value):
        obecny = self.head
        for i in range(self.size):
            if obecny.value == value:
                return obecny
            obecny = obecny.next_node
        #zaczynamy od poczatku i przechodzimy tyle razy ile jest elementow jesli pasuje zwraca wezel
        return None

    def to_list(self):
        tablica = []
        obecny = self.head
        for i in range(self.size):
            tablica.append(obecny.value)
            obecny = obecny.next_node
        #zbiera wartosci z wezlow do zwyklej listy zeby latwo je wyswietlic
        return tablica

    def count_elements(self):
        return self.size #zwraca ilosc elementow


class DoublyLinkedList(SinglyLinkedList): #lista dwukierunkowa dziedziczy po jednokierunkowej
    def add_at_beginning(self, value):
        stary_head = self.head
        super().add_at_beginning(value)
        if stary_head is not None:
            stary_head.previous_node = self.head #ustawia wskaznik poprzedniego poczatku na nowy

    def add_at_end(self, value):
        stary_tail = self.tail
        super().add_at_end(value)
        if stary_tail is not None:
            self.tail.previous_node = stary_tail #nowy koniec wskazuje na poprzedni koniec

    def remove_from_beginning(self):
        wynik = super().remove_from_beginning()
        if self.head is not None:
            self.head.previous_node = None #nowy poczatek nie ma nic przed soba
        return wynik

    def remove_from_end(self):
        if self.head is None:
            return None
        wynik = self.tail.value
        if self.size == 1:
            self.head = None
            self.tail = None
            self.size = self.size - 1
            return wynik
        self.tail = self.tail.previous_node #cofamy ogon o jeden element wstecz
        self.tail.next_node = None
        self.size = self.size - 1
        return wynik

    def remove_value(self, value):
        wezel = self.find(value) #szukamy wezla do usuniecia
        if wezel is None:
            return None
        if wezel == self.head:
            return self.remove_from_beginning()
        if wezel == self.tail:
            return self.remove_from_end()
        wezel.previous_node.next_node = wezel.next_node
        wezel.next_node.previous_node = wezel.previous_node
        self.size = self.size - 1
        return wezel.value
        #laczymy sasiadow usuwanego wezla ze soba

    def to_list_reverse(self):
        tablica = []
        obecny = self.tail
        for i in range(self.size):
            tablica.append(obecny.value)
            obecny = obecny.previous_node
        #przechodzi po liscie od konca do poczatku po wskaznikach
        return tablica


class CircularSinglyLinkedList(SinglyLinkedList): #lista cykliczna jednokierunkowa
    def add_at_beginning(self, value):
        super().add_at_beginning(value)
        self.tail.next_node = self.head #koniec wskazuje z powrotem na poczatek zeby zamknac cykl

    def add_at_end(self, value):
        super().add_at_end(value)
        self.tail.next_node = self.head

    def remove_from_beginning(self):
        wynik = super().remove_from_beginning()
        if self.tail is not None:
            self.tail.next_node = self.head
        return wynik

    def remove_from_end(self):
        wynik = super().remove_from_end()
        if self.tail is not None:
            self.tail.next_node = self.head
        return wynik

    def remove_value(self, value):
        wynik = super().remove_value(value)
        if self.tail is not None:
            self.tail.next_node = self.head
        return wynik


class CircularDoublyLinkedList(DoublyLinkedList): #lista cykliczna dwukierunkowa
    def add_at_beginning(self, value):
        super().add_at_beginning(value)
        self.tail.next_node = self.head #koniec wskazuje na poczatek
        self.head.previous_node = self.tail #poczatek wskazuje na koniec

    def add_at_end(self, value):
        super().add_at_end(value)
        self.tail.next_node = self.head
        self.head.previous_node = self.tail

    def remove_from_beginning(self):
        wynik = super().remove_from_beginning()
        if self.head is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        return wynik

    def remove_from_end(self):
        wynik = super().remove_from_end()
        if self.head is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        return wynik


class QueueFIFO: #kolejka pierwszy wchodzi pierwszy wychodzi
    def __init__(self):
        self.list = SinglyLinkedList()

    def enqueue(self, value):
        self.list.add_at_end(value) #dodaje na koniec kolejki

    def dequeue(self):
        return self.list.remove_from_beginning() #pobiera i usuwa pierwszy element

    def peek(self):
        if self.list.head is None:
            return None
        return self.list.head.value #podglada pierwszy element bez usuwania

    def to_list(self):
        return self.list.to_list()

    def count_elements(self):
        return self.list.count_elements()


class StackLIFO: #stos ostatni wchodzi pierwszy wychodzi
    def __init__(self):
        self.list = SinglyLinkedList()

    def push(self, value):
        self.list.add_at_beginning(value) #dodaje na poczatek listy

    def pop(self):
        return self.list.remove_from_beginning() #zdejmuje z poczatku

    def to_list(self):
        return self.list.to_list()

    def count_elements(self):
        return self.list.count_elements()


if __name__ == "__main__":
    l1 = SinglyLinkedList()
    print("Pusta:", l1.remove_from_beginning())

    for x in [4, 9, 4, 2]:
        l1.add_at_end(x)
    print("Przed usunieciem:", l1.to_list())
    l1.remove_value(4)
    print("Po usunieciu jednej z dwoch 4:", l1.to_list())

    c2 = CircularDoublyLinkedList()
    for x in [4, 9, 2]:
        c2.add_at_end(x)
    print("Szukaj 99:", c2.find(99))
    print("Cykl:", c2.to_list(), c2.to_list_reverse())

    q = QueueFIFO()
    for x in [4, 9, 2]:
        q.enqueue(x)
    print("FIFO:", q.dequeue(), q.dequeue(), q.dequeue(), q.dequeue())

    s = StackLIFO()
    for x in [4, 9, 2]:
        s.push(x)
    print("LIFO:", s.pop(), s.pop(), s.pop(), s.pop())
