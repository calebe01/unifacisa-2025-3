"""
Testes para a API Flask de consulta de CEP.
"""

import pytest
import json
from src.app import app


@pytest.fixture
def client():
    """Fixture para criar cliente de teste do Flask."""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_home_endpoint(client):
    """Testa o endpoint home (/) da API."""
    response = client.get('/')
    assert response.status_code == 200

    data = json.loads(response.data)
    assert data['status'] == 'API Consulta CEP está funcionando!'
    assert 'endpoints' in data


def test_cep_endpoint_sucesso(client, mocker):
    """Testa o endpoint /cep/<cep> com sucesso."""
    # Mock da função buscar_endereco
    mock_endereco = {
        "cep": "01001-000",
        "logradouro": "Praça da Sé",
        "bairro": "Sé",
        "localidade": "São Paulo",
        "uf": "SP"
    }
    mocker.patch("src.app.buscar_endereco", return_value=mock_endereco)

    response = client.get('/cep/01001000')
    assert response.status_code == 200

    data = json.loads(response.data)
    assert data['localidade'] == 'São Paulo'
    assert data['uf'] == 'SP'


def test_cep_endpoint_nao_encontrado(client, mocker):
    """Testa o endpoint /cep/<cep> quando CEP não é encontrado."""
    # Mock da função buscar_endereco retornando None
    mocker.patch("src.app.buscar_endereco", return_value=None)

    response = client.get('/cep/99999999')
    assert response.status_code == 404

    data = json.loads(response.data)
    assert data['erro'] == 'CEP não encontrado ou formato inválido'
    assert data['cep'] == '99999999'


def test_cep_formatado_endpoint_sucesso(client, mocker):
    """Testa o endpoint /cep/<cep>/formatado com sucesso."""
    # Mock da função formatar_endereco_completo
    endereco_formatado = "Praça da Sé, Sé - São Paulo/SP"
    mocker.patch("src.app.formatar_endereco_completo", return_value=endereco_formatado)

    response = client.get('/cep/01001000/formatado')
    assert response.status_code == 200

    data = json.loads(response.data)
    assert data['cep'] == '01001000'
    assert data['endereco_formatado'] == endereco_formatado


def test_cep_formatado_endpoint_nao_encontrado(client, mocker):
    """Testa o endpoint /cep/<cep>/formatado quando CEP não é encontrado."""
    # Mock da função formatar_endereco_completo retornando None
    mocker.patch("src.app.formatar_endereco_completo", return_value=None)

    response = client.get('/cep/99999999/formatado')
    assert response.status_code == 404

    data = json.loads(response.data)
    assert data['erro'] == 'CEP não encontrado ou formato inválido'
    assert data['cep'] == '99999999'
