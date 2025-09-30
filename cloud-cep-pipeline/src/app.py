"""
API Flask para consulta de CEP usando a biblioteca consulta_cep.

Endpoints:
- GET /cep/<cep> - Retorna dados brutos do endereço
- GET /cep/<cep>/formatado - Retorna endereço formatado
"""

from flask import Flask, jsonify
from consulta_cep.consulta_cep import buscar_endereco, formatar_endereco_completo

app = Flask(__name__)


@app.route('/cep/<cep>', methods=['GET'])
def obter_cep(cep: str):
    """
    Endpoint que retorna os dados brutos do endereço.

    Args:
        cep: CEP brasileiro (8 dígitos)

    Returns:
        JSON com dados do endereço ou erro se não encontrado
    """
    resultado = buscar_endereco(cep)

    if resultado is None:
        return jsonify({
            'erro': 'CEP não encontrado ou formato inválido',
            'cep': cep
        }), 404

    return jsonify(resultado), 200


@app.route('/cep/<cep>/formatado', methods=['GET'])
def obter_cep_formatado(cep: str):
    """
    Endpoint que retorna o endereço formatado.

    Args:
        cep: CEP brasileiro (8 dígitos)

    Returns:
        JSON com endereço formatado ou erro se não encontrado
    """
    resultado = formatar_endereco_completo(cep)

    if resultado is None:
        return jsonify({
            'erro': 'CEP não encontrado ou formato inválido',
            'cep': cep
        }), 404

    return jsonify({
        'cep': cep,
        'endereco_formatado': resultado
    }), 200


@app.route('/', methods=['GET'])
def home():
    """Endpoint de status da API."""
    return jsonify({
        'status': 'API Consulta CEP está funcionando!',
        'endpoints': {
            'cep_bruto': '/cep/<cep>',
            'cep_formatado': '/cep/<cep>/formatado'
        }
    }), 200


if __name__ == '__main__':
    # Para desenvolvimento local
    app.run(host='0.0.0.0', port=8080, debug=True)
