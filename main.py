import tkinter as tk
from Projekt import (
    SinglyLinkedList,
    DoublyLinkedList,
    CircularSinglyLinkedList,
    CircularDoublyLinkedList,
    QueueFIFO,
    StackLIFO,
)

struktury = {
    "Lista jednokierunkowa": SinglyLinkedList(),
    "Lista dwukierunkowa": DoublyLinkedList(),
    "Lista cykliczna jednokierunkowa": CircularSinglyLinkedList(),
    "Lista cykliczna dwukierunkowa": CircularDoublyLinkedList(),
    "Kolejka FIFO": QueueFIFO(),
    "Stos LIFO": StackLIFO(),
}

okno = tk.Tk() # tworzy glowne okno programu
okno.title("Struktury danych")

wybrana = tk.StringVar(value="Lista jednokierunkowa") # zapamietuje ktora struktura jest wybrana

tk.OptionMenu(okno, wybrana, *struktury.keys(), command=lambda _: zmien_strukture()).pack() # lista do wyboru struktury
pole = tk.Entry(okno) # pole do wpisywania liczby
pole.pack()

panel = tk.Frame(okno) # ramka na przyciski
panel.pack()

info_lbl = tk.Label(okno) # napis z informacjami o head tail i elementach
info_lbl.pack()
status_lbl = tk.Label(okno) # napis z komunikatem o ostatniej akcji lub bledzie
status_lbl.pack()

plotno = tk.Canvas(okno, width=720, height=180, bg="white") # plotno
plotno.pack()


def pobierz_liczbe():
    tekst = pole.get() # pobiera tekst z pola
    pole.delete(0, tk.END) # czysci pole po kliknieciu
    try:
        return int(tekst) # zamienia tekst na liczbe
    except ValueError:
        status_lbl.config(text="Wpisz liczbe calkowita!") # pokazuje blad jesli wpisano tekst
        return None


def odswiez(komunikat):
    s = struktury[wybrana.get()] # bierze aktualnie wybrana strukture
    baza = s.list if hasattr(s, "list") else s # dla kolejki i stosu siega do listy w srodku
    h = baza.head.value if baza.head else None # pobiera wartosc poczatku
    t = baza.tail.value if baza.tail else None # pobiera wartosc konca

    info_lbl.config(text=f"Head: {h} | Tail: {t} | Ile: {s.count_elements()} | Lista: {s.to_list()}")
    status_lbl.config(text=komunikat)

    plotno.delete("all") # czysci stare rysunki przed narysowaniem nowych
    dane = s.to_list()
    for i in range(len(dane)):
        x = 20 + i * 85
        plotno.create_rectangle(x, 60, x + 50, 100, fill="lightblue") # rysuje prostokat dla elementu
        plotno.create_text(x + 25, 80, text=str(dane[i])) # wpisuje wartosc w srodku prostokata
        if i < len(dane) - 1:
            plotno.create_line(x + 50, 80, x + 85, 80, arrow=tk.LAST) # rysuje strzalke do nastepnego


def klik(nazwa_op):
    s = struktury[wybrana.get()]
    if nazwa_op in ("add_beg", "add_end", "rem_val", "find", "enqueue", "push"):
        n = pobierz_liczbe() # pobiera liczbe tylko dla operacji ktore jej potrzebuja
        if n is None:
            return
        if nazwa_op == "add_beg":
            s.add_at_beginning(n)
            odswiez(f"Dodano {n}")
        elif nazwa_op == "add_end":
            s.add_at_end(n)
            odswiez(f"Dodano {n}")
        elif nazwa_op == "rem_val":
            odswiez(f"Usunieto: {s.remove_value(n)}")
        elif nazwa_op == "find":
            odswiez("Znaleziono" if s.find(n) else "Brak")
        elif nazwa_op == "enqueue":
            s.enqueue(n)
            odswiez(f"Dodano {n}")
        elif nazwa_op == "push":
            s.push(n)
            odswiez(f"Dodano {n}")
    else:
        # operacje bez wpisywania liczby (usuwanie z poczatku konca itp)
        if nazwa_op == "rem_beg":
            odswiez(f"Usunieto: {s.remove_from_beginning()}")
        elif nazwa_op == "rem_end":
            odswiez(f"Usunieto: {s.remove_from_end()}")
        elif nazwa_op == "dequeue":
            odswiez(f"Pobrano: {s.dequeue()}")
        elif nazwa_op == "peek":
            odswiez(f"Pierwszy: {s.peek()}")
        elif nazwa_op == "pop":
            odswiez(f"Zdjeto: {s.pop()}")


def dodaj_btn(etykieta, op):
    tk.Button(panel, text=etykieta, command=lambda: klik(op)).pack(side=tk.LEFT) # tworzy przycisk i ustawia go obok poprzedniego


def zmien_strukture():
    for w in panel.winfo_children():
        w.destroy() # usuwa stare przyciski po zmianie struktury
    nazwa = wybrana.get()
    if nazwa == "Kolejka FIFO":
        dodaj_btn("Enqueue", "enqueue")
        dodaj_btn("Dequeue", "dequeue")
        dodaj_btn("Peek", "peek")
    elif nazwa == "Stos LIFO":
        dodaj_btn("Push", "push")
        dodaj_btn("Pop", "pop")
    else:
        dodaj_btn("Dodaj poczatek", "add_beg")
        dodaj_btn("Dodaj koniec", "add_end")
        dodaj_btn("Usun poczatek", "rem_beg")
        dodaj_btn("Usun koniec", "rem_end")
        dodaj_btn("Usun wartosc", "rem_val")
        dodaj_btn("Szukaj", "find")
    odswiez("Gotowe")


zmien_strukture() # ustawia przyciski na start programu
okno.mainloop() # uruchamia glowna petle okienka
