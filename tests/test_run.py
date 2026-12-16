def test_step():
    from executor.run import step
    assert step() == "idle"
