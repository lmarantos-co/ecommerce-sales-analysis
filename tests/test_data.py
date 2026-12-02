from src.analysis import load_data

def test_order_invariants():
    d=load_data()
    assert len(d)==1250 and d.order_id.is_unique
    assert d.units.ge(1).all() and d.returned.isin([0,1]).all()
