from app.main import app

def test_health():
    c = app.test_client()
    assert c.get("/health").json == {"status": "ok"}

def test_produtos():
    c = app.test_client()
    dados = c.get("/produtos").json
    assert len(dados) == 2 and dados[0]["nome"].startswith("Brownie")
