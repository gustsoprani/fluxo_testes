from main import somar, multiplicar

def test_soma():
    assert somar(2, 3) == 5
    assert somar(-1, 1) == 0

def test_multiplicacao():
    assert multiplicar(2, 3) == 6
    assert multiplicar(4, 0) == 0