"""Fast checks for the Chicago pre-training workshops, also run by export_pretraining.py."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "assets/labs"))
import optimiser_pilot as pilot
import report_writer as writer
import station
from packed_pretrain import Decoder, pack


def check_data():
    train, valid = station.records()
    assert (len(train), len(valid)) == (1826, 365)
    assert train[-1][0] == "20221231" and valid[0][0] == "20230101"
    assert sum(t < 0 for _, t in valid) == 76
    assert station.render("20231130", 0) == "20231130 low +000 mild"
    assert station.work(32) == 24305664
    ids = [i for step in range(229) for i in station.indices(len(train), step)]
    assert sorted(ids[:1826]) == list(range(1826))
    assert ids[1826:] == list(station.permutation(1826, 43)[:6])
    return train, valid


def check_batch(train, valid):
    torch.manual_seed(0)
    model = Decoder()
    docs = [station.render(*row) for row in train[:8]]
    batch = station.encode(docs, "cpu")
    assert batch[0, 14] == ord("-") and batch[0, station.LABEL + 1] == ord("c")
    with torch.no_grad():
        actual = station.forward(model, batch)
        separate = torch.stack([model(*pack([doc])[:3])[:-1] for doc in docs])
        torch.testing.assert_close(actual, separate)
        changed = batch.clone()
        changed[:, station.LABEL + 1:] = 0
        torch.testing.assert_close(station.forward(model, changed)[:, :19], actual[:, :19])
    rows = station.encode([station.render(*r) for r in train], "cpu")
    held = station.encode([station.render(*r) for r in valid], "cpu")
    loss, bpb, cold, mild = station.train(rows, held, 32, 160, 0, replay=True)
    assert 0.65 < loss < 0.9 and 1 < bpb < 1.4 and max(cold, mild) < 0.3
    return rows, held


def check_optimisers(rows, held):
    probe = torch.diag(torch.tensor([10.0, 1.0]))
    torch.testing.assert_close(pilot.orthogonalise(probe).diag(), torch.tensor([0.7020, 0.7087]),
                               rtol=0, atol=0.0002)
    batches = [rows[station.indices(len(rows), i)] for i in range(16)]
    results = {name: pilot.trial(name, 0.01, 16, 0, batches, held)
               for name in [*pilot.GRID, "standard", "mup"]}
    assert results["standard"] == results["mup"]
    assert results["adafactor"][2] < results["muon"][2] < results["adamw"][2]
    for method in results:
        assert 0 < results[method][0] < 6


def check_writer(train, rows):
    plan = train[1096:1162]  # two chunks, including a short final one
    base = rows[:1096]
    with TemporaryDirectory() as folder:
        path = Path(folder) / "lab.db"
        db = writer.journal(path, "cpu", 0.85)
        assert not writer.produce(db, base, plan, 0.85, 1)
        assert db.execute("SELECT COUNT(*) FROM attempts").fetchone()[0] == 64
        db.close()
        db = writer.journal(path, "cpu", 0.85)
        assert writer.produce(db, base, plan, 0.85, None)
        complete = writer.journal(":memory:", "cpu", 0.85)
        assert writer.produce(complete, base, plan, 0.85, None)
        query = "SELECT * FROM attempts ORDER BY writer, draw, day"
        assert db.execute(query).fetchall() == complete.execute(query).fetchall()
        pools = writer.audit(db, plan)
        assert set(pools["verified"]) <= set(pools["rule"])
        assert [s[:18] for s in pools["first"]] == [s[:18] for s in pools["corrected"]]
        db.close()
        complete.close()
        try:
            writer.journal(path, "cpu", 1.2)
        except ValueError as error:
            assert "Different recipe" in str(error)
        else:
            raise AssertionError("Allowed a change in sampling temperature")


if __name__ == "__main__":
    torch.set_num_threads(1)
    train, valid = check_data()
    rows, held = check_batch(train, valid)
    check_optimisers(rows, held)
    check_writer(train, rows)
