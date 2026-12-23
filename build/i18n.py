"""Turns a Portuguese SVG into two files: <name>.pt-BR.svg (original) and <name>.svg (English)."""
import sys
from pathlib import Path

EN = {
    # banner
    "INVENTÁRIO": "INVENTORY",
    "dev back-end júnior · belém, pa": "junior back-end dev · belém, brazil",
    "construindo coisas": "building things",
    "aprendendo no caminho": "learning along the way",
    "salvando progresso": "saving progress",
    "Não sei como vou me sentir quando estiver morto,": "I don't know how I'll feel when I'm dead,",
    "mas não quero me arrepender da maneira como vivi.": "but I don't want to regret the way I lived.",
    # cards
    "[ EQUIPAMENTO ]": "[ EQUIPMENT ]",
    "[ MISSÃO ]": "[ MISSION ]",
    "loja vendendo pelo WhatsApp: bot oficial,": "a shop selling on WhatsApp: official bot,",
    "Pix automático, estoque sem venda duplicada": "automatic Pix, no double-selling of stock",
    "e painel para o lojista.": "and a dashboard for the owner.",
    "EM USO NUMA LOJA": "IN USE AT A SHOP",
    "controle de vendas e estoque para o": "sales and inventory control for the",
    "pequeno comerciante que ainda anota tudo": "small shop owner who still writes it all",
    "no caderno, na planilha ou no WhatsApp.": "in a notebook, spreadsheet or WhatsApp.",
    "app de estudos: cada tema vira um disco": "study app: each topic becomes a record",
    "que gira enquanto você foca e evolui": "that spins while you focus and levels up",
    "quanto mais você estuda.": "the more you study.",
    "agenda online para barbearias e salões:": "online booking for barbershops and salons:",
    "o cliente marca sozinho pelo link e o": "customers book through a link and the",
    "dono acompanha tudo pelo celular.": "owner follows it all on their phone.",
    "EM ANDAMENTO": "IN PROGRESS",
    # graph
    "[ HISTÓRICO ]": "[ HISTORY ]",
    "contribuições no último ano": "contributions in the last year",
    ">menos<": ">less<",
    ">mais<": ">more<",
}


def emit(path):
    path = Path(path)
    pt = path.read_text(encoding="utf-8")
    path.with_suffix(".pt-BR.svg").write_text(pt, encoding="utf-8")
    en = pt
    for a, b in EN.items():
        en = en.replace(a, b)
    path.write_text(en, encoding="utf-8")


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        emit(arg)
