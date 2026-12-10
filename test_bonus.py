import copy

import pytest

from bonus import bonus


# ---------------------------------------------------------------------------
# Çoklu Koşul Kapsama (Multiple-Condition Coverage) — Test 1-3: Boş listeler
# Koşul: (not employees) OR (not departments) -> ERRCODE = 1
# ---------------------------------------------------------------------------


def test_01_her_iki_liste_bos():
    """Test 1: employees boş (T) ve departments boş (T) -> ERRCODE = 1."""
    employees = []
    departments = []

    errcode = bonus(employees, departments)

    assert errcode == 1
    assert employees == []
    assert departments == []


def test_02_calisan_listesi_bos():
    """Test 2: employees boş (T) ve departments dolu (F) -> ERRCODE = 1, veriye dokunulmaz."""
    employees = []
    departments = [
        {"name": "Satış", "sales": 500000},
        {"name": "Ar-Ge", "sales": 350000},
    ]
    departments_before = copy.deepcopy(departments)

    errcode = bonus(employees, departments)

    assert errcode == 1
    assert employees == []
    assert departments == departments_before


def test_03_departman_listesi_bos():
    """Test 3: employees dolu (F) ve departments boş (T) -> ERRCODE = 1, maaşlara dokunulmaz."""
    employees = [
        {"name": "Ayşe", "dept": "Satış", "code": "S", "salary": 120000},
        {"name": "Mehmet", "dept": "Satış", "code": "M", "salary": 140000},
    ]
    departments = []
    employees_before = copy.deepcopy(employees)

    errcode = bonus(employees, departments)

    assert errcode == 1
    assert employees == employees_before
    assert departments == []


# ---------------------------------------------------------------------------
# Sınır Değer Analizi (Boundary Value Analysis) — Test 5-6
# Zam kuralı: salary >= 150000 veya code == "M" -> +1000, aksi hâlde +2000
# ---------------------------------------------------------------------------


def test_05_maas_sinirinin_alti_esigi_ve_ustu():
    """Test 5: 149999.99 / 150000.00 / 150000.01 maaşları ve eşit satışlı iki departman.

    - ALLY (149999.99): sınırın hemen altı -> +2000
    - BEST (150000.00): tam sınır -> +1000
    - CELTO (150000.01): sınırın hemen üstü -> +1000
    D33 ve D36 aynı (maksimum) satışa sahip; ikisi de işlenmeli -> ERRCODE = 0.
    """
    employees = [
        {"name": "ALLY", "code": "E", "dept": "D36", "salary": 149999.99},
        {"name": "BEST", "code": "E", "dept": "D33", "salary": 150000.00},
        {"name": "CELTO", "code": "E", "dept": "D33", "salary": 150000.01},
    ]
    departments = [
        {"dept": "D33", "sales": 55400.01},
        {"dept": "D36", "sales": 55400.01},
    ]
    departments_before = copy.deepcopy(departments)
    employees_before = copy.deepcopy(employees)

    errcode = bonus(employees, departments)

    assert errcode == 0
    assert len(employees) == 3
    assert employees[0]["salary"] == pytest.approx(151999.99)
    assert employees[1]["salary"] == pytest.approx(151000.00)
    assert employees[2]["salary"] == pytest.approx(151000.01)
    # Maaş dışındaki alanlar ve kayıt sırası değişmemeli
    for once, sonra in zip(employees_before, employees):
        assert {k: v for k, v in once.items() if k != "salary"} == {
            k: v for k, v in sonra.items() if k != "salary"
        }
    assert departments == departments_before


def test_06_tek_calisan_tek_departman_ust_sinir():
    """Test 6: ESIZE = 1, DSIZE = 1; yönetici (M) maaşı üst sınır 299999.99'a ulaşır.

    CHIEF (M, 298999.99) -> +1000 -> 299999.99, ERRCODE = 0.
    """
    employees = [
        {"name": "CHIEF", "code": "M", "dept": "D99", "salary": 298999.99},
    ]
    departments = [
        {"dept": "D99", "sales": 99000.00},
    ]
    departments_before = copy.deepcopy(departments)

    errcode = bonus(employees, departments)

    assert errcode == 0
    assert len(employees) == 1
    assert employees[0]["salary"] == pytest.approx(299999.99)
    assert employees[0]["name"] == "CHIEF"
    assert employees[0]["code"] == "M"
    assert employees[0]["dept"] == "D99"
    assert departments == departments_before
