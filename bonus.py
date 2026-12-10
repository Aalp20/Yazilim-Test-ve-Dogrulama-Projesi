def bonus(employees, departments):
    """employees içindeki salary alanlarını yerinde günceller.

    Dönüş: 0 = başarılı, 1 = liste(ler) boş,
           2 = maksimum satışlı departmanda eşleşen çalışan yok.
    """
    if not employees or not departments:
        return 1

    raise NotImplementedError


def main():
    """Örnek çalışan ve departman verileriyle bonus fonksiyonunu çalıştırır."""
    employees = [
        {"name": "Ayşe", "dept": "Satış", "code": "S", "salary": 120000},
        {"name": "Mehmet", "dept": "Satış", "code": "M", "salary": 140000},
        {"name": "Zeynep", "dept": "Ar-Ge", "code": "D", "salary": 160000},
    ]
    departments = [
        {"name": "Satış", "sales": 500000},
        {"name": "Ar-Ge", "sales": 350000},
    ]

    errcode = bonus(employees, departments)
    print(f"ERRCODE: {errcode}")
    for emp in employees:
        print(emp)


if __name__ == "__main__":
    main()
