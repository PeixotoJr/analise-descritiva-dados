"""Testa os dois aplicativos Streamlit sem navegador: carrega, move os controles e confere valores."""

from pathlib import Path

from streamlit.testing.v1 import AppTest

LAB = Path(__file__).resolve().parents[2] / "laboratorios"


def abrir(caminho):
    app = AppTest.from_file(str(LAB / caminho), default_timeout=90).run()
    assert not app.exception
    return app


def medidas(app):
    return {m.label: m.value for m in app.metric}


def test_unidade_1():
    app = abrir("unidade_01/app_unidade_01.py")
    for c in app.checkbox:
        c.check()
    app.run()
    assert not app.exception
    assert [m.value for m in app.metric] == ["3.000", "1.604", "877"]
    app.radio[0].set_value(app.radio[0].options[1]).run()
    assert not app.exception
    app.multiselect[0].set_value([]).run()
    assert not app.exception and app.warning
    assert "Aplicativo**" in app.markdown[-1].value
    app.slider[0].set_value(40).run()
    assert "nenhum canal" in app.markdown[-1].value


def test_painel_numeros_conhecidos():
    v = medidas(abrir("unidade_04/app_painel_aroeira.py"))
    assert (v["Taxa de atraso"], v["Aplicativo"], v["Pedidos"], v["Entregues em até 7 dias"]) == ("10,7%", "21,4%", "3.000", "89,3%")


def test_painel_filtros():
    app = abrir("unidade_04/app_painel_aroeira.py")
    app.multiselect[0].set_value(["Aplicativo"]).run()
    v = medidas(app)
    assert (v["Taxa no filtro"], v["Parte dos atrasos da rede"]) == ("21,4%", "34,4%")
    app.multiselect[1].set_value(["Eletro"])
    app.multiselect[2].set_value(["Maracanaú"]).run()
    v = medidas(app)
    assert (v["Taxa no filtro"], v["Pedidos"]) == ("—", "14"), "grupo pequeno não pode exibir taxa"
    app.multiselect[0].set_value([]).run()
    assert not app.exception and app.warning
    app.multiselect[0].set_value(["Site"]).run()
    app.radio[0].set_value("cidade").run()
    app.slider[0].set_value(7).run()
    assert not app.exception
