# Use uma imagem base oficial do Python
FROM python:3.11-slim

# Definir diretório de trabalho no container
WORKDIR /app

# Copiar arquivo de dependências
COPY requirements.txt .

# Instalar as dependências
RUN pip install --no-cache-dir -r requirements.txt

# Copiar apenas os arquivos necessários da aplicação
COPY src/ ./src/

# Expor a porta em que a API vai rodar
EXPOSE 8080

# Definir variável de ambiente para o Python encontrar os módulos
ENV PYTHONPATH=/app/src

# Comando para iniciar a aplicação Flask
CMD ["python", "src/app.py"]