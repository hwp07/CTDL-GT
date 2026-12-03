product = [
    {'p01', 'tivi', 5000000},
    {'p02', 'laptop', 15000000},
    {'p03', 'dien_thoai', 8000000},
    {'p04', 'tu_lanh', 7000000},
    {'p05', 'may_giat', 6500000}
]

def showlist(product):
    if not product:
        return

    print(product[0])
    showlist(product[1:])

showlist(product)