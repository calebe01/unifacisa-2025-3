const Web3 = require('web3');
const fs = require('fs');
const path = require('path');

// Conecta ao Ganache (porta padrão 7545)
const web3 = new Web3('http://localhost:7545');

async function deploy() {
    try {
        // Carrega o contrato compilado
        const contractPath = path.resolve(__dirname, 'build', 'PatientRegistry.json');
        const contractJson = JSON.parse(fs.readFileSync(contractPath, 'utf8'));
        
        // Pega as contas do Ganache
        const accounts = await web3.eth.getAccounts();
        console.log('Contas disponíveis:', accounts.length);
        console.log('Conta de deploy:', accounts[0]);
        
        // Cria o contrato
        const contract = new web3.eth.Contract(contractJson.abi);
        
        console.log('Fazendo deploy do contrato...');
        
        // Deploy do contrato
        const deployedContract = await contract
            .deploy({ data: '0x' + contractJson.bytecode })
            .send({
                from: accounts[0],
                gas: 3000000,
                gasPrice: '20000000000'
            });
        
        console.log('Contrato deployado com sucesso!');
        console.log('Endereço do contrato:', deployedContract.options.address);
        
        // Salva o endereço do contrato
        const deployInfo = {
            address: deployedContract.options.address,
            abi: contractJson.abi,
            deployedAt: new Date().toISOString(),
            network: 'ganache'
        };
        
        fs.writeFileSync(
            path.resolve(__dirname, 'deployed-contract.json'),
            JSON.stringify(deployInfo, null, 2)
        );
        
        console.log('Informações de deploy salvas em: deployed-contract.json');
        
    } catch (error) {
        console.error('Erro no deploy:', error.message);
        process.exit(1);
    }
}

deploy();