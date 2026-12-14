from jobs.revenue_rollup import rollup


def test_rollup(tmp_path):
    p = tmp_path / "o.csv"
    p.write_text("id,customer_id,country,total_cents,created_at\n1,c,LT,100,x\n2,c,LT,50,x\n3,c,DE,10,x\n")
    assert rollup(p) == {"LT": 150, "DE": 10}
