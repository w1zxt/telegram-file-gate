from app import allowed
def test_membership():
    assert allowed("member") and allowed("administrator")
    assert not allowed("left") and not allowed("kicked")
    assert allowed("restricted",True) and not allowed("restricted",False)
