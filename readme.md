# FormaRajzoló DG

## Hallgató
- Név: Deli Gábor
- Neptun: BLXBDQ
- Tantárgy: Szkript nyelvek
- Monogram: DG

## Feladat rövid leírása
A program egy egyszerű grafikus "FormaRajzoló".
A felhasználó a billentyűkkel választ formát és színt, majd egérkattintással helyezi el az alakzatokat a képernyőn.
Az alakzatok adatai (forma, pozíció, méret, szín) egy saját osztály (`ShapeDataDG`) példányaiban tárolódnak.
A `p` billentyű megnyomásával a konzolra kiíródik az összes eddig rajzolt alakzat listája.

## Használt modulok

### Tanult modulok
- `turtle` – grafikus ablak és rajzolás
- `time` – idő méréséhez

### Saját modulok

#### `rajzmodul_dg.py`
- `draw_circle_dg(x, y, size, color)`
- `draw_square_dg(x, y, size, color)`
- `draw_triangle_dg(x, y, size, color)`

#### `adatok_dg.py`
- Osztály: `ShapeDataDG`
  - Metódus: `to_text_dg()`
- Függvény: `shape_list_to_text_dg(shapes)`

### Főprogram: `main.py`
- Osztály: `ShapeAppDG`
  - `draw_info_dg()`
  - `handle_click_dg(x, y)`
  - `set_circle_dg()`
  - `set_square_dg()`
  - `set_triangle_dg()`
  - `set_color_red_dg()`
  - `set_color_green_dg()`
  - `set_color_blue_dg()`
  - `print_shapes_dg()`
- Belépési pont: `main()` függvény (innen indul a program)

## Futtatás
```bash
python main.py
