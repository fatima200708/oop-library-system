from src.library import Library
from datetime import date
def test_add_book():
    lib = Library()
    lib.add_book("B1", "Python", "Ali")

    assert "B1" in lib.books
def test_add_member():
    lib = Library()
    lib.add_member("M1", "Ahmed")

    assert "M1" in lib.members
def test_borrow_book():
    lib = Library()

    lib.add_book("B1", "Python", "Ali")
    lib.add_member("M1", "Ahmed")

    lib.borrow_book("M1", "B1", date.today())

    assert not lib.books["B1"].available
def test_return_book():
    lib = Library()

    lib.add_book("B1", "Python", "Ali")
    lib.add_member("M1", "Ahmed")

    lib.borrow_book("M1", "B1", date.today())
    lib.return_book("M1", "B1", date.today())

    assert lib.books["B1"].available
import pytest

def test_borrow_limit():
    lib = Library()

    lib.add_member("M1", "Ahmed")

    lib.add_book("B1","A","A")
    lib.add_book("B2","B","B")
    lib.add_book("B3","C","C")
    lib.add_book("B4","D","D")

    lib.borrow_book("M1","B1",date.today())
    lib.borrow_book("M1","B2",date.today())
    lib.borrow_book("M1","B3",date.today())

    with pytest.raises(ValueError):
        lib.borrow_book("M1","B4",date.today())
def test_borrow_unavailable_book():
    import pytest

    lib = Library()

    lib.add_book("B1","Python","Ali")
    lib.add_member("M1","Ahmed")
    lib.add_member("M2","Sara")

    lib.borrow_book("M1","B1",date.today())

    with pytest.raises(ValueError):
        lib.borrow_book("M2","B1",date.today())
import pytest

def test_invalid_member():
    lib = Library()
    lib.add_book("B1","Python","Ali")

    with pytest.raises(ValueError):
        lib.borrow_book("M1","B1",date.today())
def test_invalid_book():
    import pytest

    lib = Library()
    lib.add_member("M1","Ahmed")

    with pytest.raises(ValueError):
        lib.borrow_book("M1","B1",date.today())
