// SPDX-License-Identifier: MIT
pragma solidity ^0.7.6;
pragma abicoder v2;

/**
 * @title PatientRegistry
 * @dev Contrato para gerenciamento de cadastro de pacientes em blockchain
 * @author Sistema de Saúde Descentralizado
 */
contract PatientRegistry {
    
    // Estrutura que define os dados de um paciente
    struct Patient {
        string nome;        // Nome completo do paciente
        string cpf;         // CPF como identificador único
        uint256 idade;      // Idade em anos (deve ser > 12)
        string endereco;    // Endereço residencial (opcional)
        bool exists;        // Flag para verificar se o paciente existe
    }
    
    // Mapeamento: CPF → Dados do Paciente (como um dicionário)
    mapping(string => Patient) private patients;
    
    // Array para armazenar todos os CPFs cadastrados (para listagem)
    string[] private cpfList;
    
    // Evento emitido quando um paciente é cadastrado com sucesso
    event PatientRegistered(string cpf, string nome, uint256 idade);
    
    /**
     * @dev Modificador para validar dados do paciente antes do cadastro
     * @param _nome Nome do paciente (não pode estar vazio)
     * @param _cpf CPF do paciente (não pode estar vazio e deve ser único)
     * @param _idade Idade do paciente (deve ser maior que 12 anos)
     */
    modifier validPatientData(string memory _nome, string memory _cpf, uint256 _idade) {
        require(bytes(_nome).length > 0, "Nome nao pode estar vazio");
        require(bytes(_cpf).length > 0, "CPF nao pode estar vazio");
        require(_idade > 12, "Idade deve ser maior que 12 anos");
        require(!patients[_cpf].exists, "CPF ja cadastrado");
        _; // Continua a execução da função
    }
    
    function registerPatient(
        string memory _nome,
        string memory _cpf,
        uint256 _idade,
        string memory _endereco
    ) public validPatientData(_nome, _cpf, _idade) {
        patients[_cpf] = Patient({
            nome: _nome,
            cpf: _cpf,
            idade: _idade,
            endereco: _endereco,
            exists: true
        });
        
        cpfList.push(_cpf);
        
        emit PatientRegistered(_cpf, _nome, _idade);
    }
    
    function getPatient(string memory _cpf) public view returns (
        string memory nome,
        string memory cpf,
        uint256 idade,
        string memory endereco
    ) {
        require(patients[_cpf].exists, "Paciente nao encontrado");
        
        Patient memory patient = patients[_cpf];
        return (patient.nome, patient.cpf, patient.idade, patient.endereco);
    }
    
    function getAllPatients() public view returns (
        string[] memory nomes,
        string[] memory cpfs,
        uint256[] memory idades,
        string[] memory enderecos
    ) {
        uint256 length = cpfList.length;
        
        nomes = new string[](length);
        cpfs = new string[](length);
        idades = new uint256[](length);
        enderecos = new string[](length);
        
        for (uint256 i = 0; i < length; i++) {
            Patient memory patient = patients[cpfList[i]];
            nomes[i] = patient.nome;
            cpfs[i] = patient.cpf;
            idades[i] = patient.idade;
            enderecos[i] = patient.endereco;
        }
        
        return (nomes, cpfs, idades, enderecos);
    }
    
    function getTotalPatients() public view returns (uint256) {
        return cpfList.length;
    }
    
    function patientExists(string memory _cpf) public view returns (bool) {
        return patients[_cpf].exists;
    }
}