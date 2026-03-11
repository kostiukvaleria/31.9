from simulation import find_min_time

def main():
    N = 1000   # кількість глядачів
    m = 5      # кількість турнікетів
    t1 = 5     # максимальний час проходження

    T = find_min_time(N, m, t1)

    print("Мінімальний час приходу до матчу:", T)

if name == "main":
    main()
