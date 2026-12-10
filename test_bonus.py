import copy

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
