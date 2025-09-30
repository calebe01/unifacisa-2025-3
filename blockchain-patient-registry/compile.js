const fs = require('fs');
const path = require('path');
const solc = require('solc');

// Lê o arquivo do contrato
const contractPath = path.resolve(__dirname, 'contracts', 'PatientRegistry.sol');
const source = fs.readFileSync(contractPath, 'utf8');

// Configuração do compilador
const input = {
    language: 'Solidity',
    sources: {
        'PatientRegistry.sol': {
            content: source,
        },
    },
    settings: {
        outputSelection: {
            '*': {
                '*': ['*'],
            },
        },
    },
};

// Compila o contrato
console.log('Compilando contrato...');
const output = JSON.parse(solc.compile(JSON.stringify(input)));

// Verifica se houve erros
if (output.errors) {
    output.errors.forEach(error => {
        if (error.severity === 'error') {
            console.error('Erro de compilação:', error.formattedMessage);
            process.exit(1);
        } else {
            console.warn('Aviso:', error.formattedMessage);
        }
    });
}

// Extrai o bytecode e ABI
const contract = output.contracts['PatientRegistry.sol']['PatientRegistry'];
const bytecode = contract.evm.bytecode.object;
const abi = contract.abi;

// Salva os arquivos compilados
const buildDir = path.resolve(__dirname, 'build');
if (!fs.existsSync(buildDir)) {
    fs.mkdirSync(buildDir);
}

fs.writeFileSync(
    path.resolve(buildDir, 'PatientRegistry.json'),
    JSON.stringify({
        contractName: 'PatientRegistry',
        abi: abi,
        bytecode: bytecode,
    }, null, 2)
);

console.log('Contrato compilado com sucesso!');
console.log('Arquivo salvo em: build/PatientRegistry.json');