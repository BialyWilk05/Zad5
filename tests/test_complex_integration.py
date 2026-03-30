import pytest
from src.manager import Manager
from src.models import Parameters
from src.models import Bill

def test_apartment_costs():
    manager = Manager(Parameters())
    assert manager.get_apartment_costs('apart-polanka', 2025, 1) == 910.0
    assert manager.get_apartment_costs('A1', 2024, 3) is None
    assert manager.get_apartment_costs('apart-polanka', 1990, 1) == 0.0




def test_apartment_costs_with_optional_parameters():
    manager = Manager(Parameters())
    manager.bills.append(Bill(
        apartment='apart-polanka',
        date_due='2025-03-15',
        settlement_year=2025,
        settlement_month=2,
        amount_pln=1250.0,
        type='rent'
    ))

    manager.bills.append(Bill(
        apartment='apart-polanka',
        date_due='2024-03-15',
        settlement_year=2024,
        settlement_month=2,
        amount_pln=1150.0,
        type='rent'
    ))

    manager.bills.append(Bill(
        apartment='apart-polanka',
        date_due='2024-02-02',
        settlement_year=2024,
        settlement_month=1,
        amount_pln=222.0,
        type='electricity'
    ))

    costs = manager.get_apartment_costs('apartment-1', 2024, 1)
    assert costs is None

    costs = manager.get_apartment_costs('apart-polanka', 2024, 3)
    assert costs == 0.0

    costs = manager.get_apartment_costs('apart-polanka', 2024, 1)
    assert costs == 222.0

    costs = manager.get_apartment_costs('apart-polanka', 2025, 1)
    assert costs == 910.0
    
    costs = manager.get_apartment_costs('apart-polanka', 2024)
    assert costs == 1372.0

    costs = manager.get_apartment_costs('apart-polanka')
    assert costs == 3532.0

def test_apartment_settlement():
    manager = Manager(Parameters())
    settlement = manager.get_apartment_settlement('apart-polanka', 2025, 1)
    assert settlement is not None
    print(f"Bilans wynosi: {settlement}")

def test_tenant_settlements_final():
    manager = Manager(Parameters())
    
    res_3 = manager.get_tenant_settlements('apart-polanka', 2025, 1)
    assert len(res_3) == 3
    assert 'tenant-1' in res_3
    assert 'tenant-2' in res_3
    assert 'tenant-3' in res_3
    assert res_3['tenant-1'] == 303.33

    manager.tenants.pop('tenant-2')
    manager.tenants.pop('tenant-3')
    res_1 = manager.get_tenant_settlements('apart-polanka', 2025, 1)
    assert len(res_1) == 1
    assert res_1['tenant-1'] == 910.0

    manager.tenants.pop('tenant-1')
    res_0 = manager.get_tenant_settlements('apart-polanka', 2025, 1)
    assert res_0 == {}
    assert len(res_0) == 0

    res_none = manager.get_tenant_settlements('nie-ma-mnie', 2025, 1)
    assert res_none == {}