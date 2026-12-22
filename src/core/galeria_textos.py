"""O que os bilhetes da galeria trazem escrito em cada língua: os rótulos fixos e o texto de exemplo (o que sai quando ainda não se escreveu nada).

Cada entrada: título, organização, três prémios, data do sorteio, e os rótulos «Nº», «Nome:» e «Tel.:». A data é sempre 31/12/2099, escrita à maneira de cada língua.
"""
from __future__ import annotations

from functools import lru_cache
from typing import NamedTuple

from . import letras


class Bilhete(NamedTuple):
    titulo: str
    organizacao: str
    premios: tuple[str, str, str]
    data: str
    numero: str
    nome: str
    telefone: str


BILHETES: dict[str, Bilhete] = {
    "pt": Bilhete("RIFA DE EXEMPLO", "Associação Imaginária · Festa de Exemplo",
                  ("1.º Prémio: Cabaz de exemplo", "2.º Prémio: Vale de exemplo", "3.º Prémio: Livro de exemplo"), "Sorteio: 31/12/2099", "Nº", "Nome:", "Tel.:"),
    "pt-br": Bilhete("RIFA DE EXEMPLO", "Associação Imaginária · Festa de Exemplo",
                     ("1º Prêmio: Cesta de exemplo", "2º Prêmio: Vale de exemplo", "3º Prêmio: Livro de exemplo"), "Sorteio: 31/12/2099", "Nº", "Nome:", "Tel.:"),
    "en": Bilhete("SAMPLE RAFFLE", "Imaginary Association · Sample Fair",
                  ("1st Prize: Sample hamper", "2nd Prize: Sample voucher", "3rd Prize: Sample book"), "Draw: 31 Dec 2099", "No.", "Name:", "Tel.:"),
    "es": Bilhete("RIFA DE EJEMPLO", "Asociación Imaginaria · Fiesta de Ejemplo",
                  ("1.er premio: Cesta de ejemplo", "2.º premio: Vale de ejemplo", "3.er premio: Libro de ejemplo"), "Sorteo: 31/12/2099", "N.º", "Nombre:", "Tel.:"),
    "fr": Bilhete("TOMBOLA EXEMPLE", "Association Imaginaire · Fête d'exemple",
                  ("1er lot : Panier garni", "2e lot : Bon d'achat", "3e lot : Livre"), "Tirage : 31/12/2099", "N°", "Nom :", "Tél. :"),
    "de": Bilhete("MUSTER-TOMBOLA", "Musterverein · Musterfest",
                  ("1. Preis: Geschenkkorb", "2. Preis: Gutschein", "3. Preis: Buch"), "Ziehung: 31.12.2099", "Nr.", "Name:", "Tel.:"),
    "it": Bilhete("LOTTERIA DI ESEMPIO", "Associazione Immaginaria · Festa di Esempio",
                  ("1° premio: Cesto di esempio", "2° premio: Buono di esempio", "3° premio: Libro di esempio"), "Estrazione: 31/12/2099", "N°", "Nome:", "Tel.:"),
    "nl": Bilhete("VOORBEELDLOTERIJ", "Denkbeeldige Vereniging · Voorbeeldfeest",
                  ("1e prijs: Cadeaumand", "2e prijs: Waardebon", "3e prijs: Boek"), "Trekking: 31-12-2099", "Nr.", "Naam:", "Tel.:"),
    "pl": Bilhete("PRZYKŁADOWA LOTERIA", "Fikcyjne Stowarzyszenie · Przykładowy Festyn",
                  ("1. nagroda: Kosz upominkowy", "2. nagroda: Bon podarunkowy", "3. nagroda: Książka"), "Losowanie: 31.12.2099", "Nr", "Imię:", "Tel.:"),
    "sv": Bilhete("EXEMPELLOTTERI", "Påhittade Föreningen · Exempelfesten",
                  ("1:a pris: Presentkorg", "2:a pris: Presentkort", "3:e pris: Bok"), "Dragning: 2099-12-31", "Nr", "Namn:", "Tel.:"),
    "cs": Bilhete("UKÁZKOVÁ TOMBOLA", "Smyšlený spolek · Ukázková slavnost",
                  ("1. cena: Dárkový koš", "2. cena: Poukaz", "3. cena: Kniha"), "Losování: 31. 12. 2099", "Č.", "Jméno:", "Tel.:"),
    "ro": Bilhete("TOMBOLĂ EXEMPLU", "Asociația Imaginară · Serbarea Exemplu",
                  ("Premiul 1: Coș cadou", "Premiul 2: Voucher", "Premiul 3: Carte"), "Tragere: 31.12.2099", "Nr.", "Nume:", "Tel.:"),
    "el": Bilhete("ΔΕΙΓΜΑ ΛΑΧΕΙΟΦΟΡΟΥ", "Φανταστικός Σύλλογος · Γιορτή-δείγμα",
                  ("1ο βραβείο: Καλάθι δώρων", "2ο βραβείο: Δωροεπιταγή", "3ο βραβείο: Βιβλίο"), "Κλήρωση: 31/12/2099", "Αρ.", "Όνομα:", "Τηλ.:"),
    "ru": Bilhete("ПРИМЕР ЛОТЕРЕИ", "Вымышленная ассоциация · Пример праздника",
                  ("1-й приз: Подарочная корзина", "2-й приз: Сертификат", "3-й приз: Книга"), "Розыгрыш: 31.12.2099", "№", "Имя:", "Тел.:"),
    "tr": Bilhete("ÖRNEK ÇEKİLİŞ", "Hayali Dernek · Örnek Şenlik",
                  ("1. ödül: Hediye sepeti", "2. ödül: Hediye çeki", "3. ödül: Kitap"), "Çekiliş: 31.12.2099", "No", "Ad:", "Tel.:"),
    "zh": Bilhete("抽奖券示例", "虚构协会 · 示例活动",
                  ("一等奖：礼品篮", "二等奖：代金券", "三等奖：图书"), "抽奖日期：2099年12月31日", "编号", "姓名：", "电话："),
    "ja": Bilhete("くじ券サンプル", "架空の会 · サンプル祭り",
                  ("1等：ギフトセット", "2等：商品券", "3等：本"), "抽選日：2099年12月31日", "番号", "氏名：", "電話："),
    "ko": Bilhete("추첨권 예시", "가상 협회 · 예시 행사",
                  ("1등: 선물 바구니", "2등: 상품권", "3등: 책"), "추첨일: 2099년 12월 31일", "번호", "이름:", "전화:"),
    "hi": Bilhete("नमूना रैफ़ल", "काल्पनिक संस्था · नमूना मेला",
                  ("पहला पुरस्कार: उपहार टोकरी", "दूसरा पुरस्कार: वाउचर", "तीसरा पुरस्कार: किताब"), "ड्रॉ: 31/12/2099", "सं.", "नाम:", "फ़ोन:"),
    "ca": Bilhete("RIFA D'EXEMPLE", "Associació Imaginària · Festa d'Exemple",
                  ("1r premi: Cistella d'exemple", "2n premi: Val d'exemple", "3r premi: Llibre d'exemple"), "Sorteig: 31/12/2099", "Nº", "Nom:", "Tel.:"),
    "uk": Bilhete("ЗРАЗОК ЛОТЕРЕЇ", "Вигадана асоціація · Зразок свята",
                  ("1-й приз: Подарунковий кошик", "2-й приз: Сертифікат", "3-й приз: Книга"), "Розіграш: 31.12.2099", "№", "Ім'я:", "Тел.:"),
    "id": Bilhete("CONTOH UNDIAN", "Asosiasi Khayalan · Acara Contoh",
                  ("Hadiah 1: Keranjang hadiah", "Hadiah 2: Voucer", "Hadiah 3: Buku"), "Pengundian: 31/12/2099", "No.", "Nama:", "Telp.:"),
    "vi": Bilhete("VÉ SỐ MẪU", "Hội Tưởng Tượng · Lễ Hội Mẫu",
                  ("Giải nhất: Giỏ quà", "Giải nhì: Phiếu quà tặng", "Giải ba: Sách"), "Bốc thăm: 31/12/2099", "Số", "Tên:", "ĐT:"),
}


@lru_cache(maxsize=None)
def bilhete(lingua: str) -> Bilhete:
    """Os textos de `lingua` que as letras do PDF sabem desenhar: português se a língua não existe, inglês se não há letra para ela (hindi: ver `core.letras`)."""
    b = BILHETES.get(lingua, BILHETES["pt"])
    todos = (b.titulo, b.organizacao, *b.premios, b.data, b.numero, b.nome, b.telefone)
    return BILHETES["en"] if any(letras.em_falta(x) for x in todos) else b
