# Extração e Classificação de Notas Fiscais com AWS 

## 📌 Objetivo 
 Construir uma solução automatizada para receber imagens de notas fiscais em arquivo ZIP, extrair informações importantes usando AWS Textract, refinar os dados com técnicas de NLP e LLM, classificar a forma de pagamento e armazenar tudo organizado em buckets no S3.

## ✨ Funcionalidades 

- Recebimento de arquivos .zip contendo imagens de notas fiscais via API Gateway.  
- Extração de texto utilizando AWS Textract.  
- Processamento de texto com NLP (NLTK).  
- Refinamento semântico com LLM via Amazon Bedrock (Nova Pro).  
- Classificação da forma de pagamento (dinheiro ou outros).  
- Armazenamento em pastas separadas no S3 com base na classificação.  
- Retorno estruturado em formato JSON com os dados extraídos da nota fiscal.  

## 👟 Passos Seguidos 
1. Configuração da API REST - https://rxz4qmfjh0.execute-api.us-east-1.amazonaws.com/invoice/api/v1/invoice
2. Construção da função Lambda principal (`lambda_handler.py`) como ponto de entrada.  
3. Implementação do serviço de extração de imagens a partir de `.zip` (`unzip_service.py`).  
4. Integração com AWS S3 para upload das imagens (`send_to_s3_service.py`).  
5. Extração de texto com AWS Textract (`textract_service.py`).  
6. Refino textual com técnicas de NLP (`nlp_service.py`).  
7. Refinamento semântico com LLM via Amazon Bedrock (`refinement_with_llm_service.py`).  
8. Classificação da nota com base na forma de pagamento (`file_classifier_service.py`).  
9. Estruturação e resposta final no retorno da API.  

## 📚 Metodologia Adotada 

Optamos por dividir o processamento em etapas modulares, cada uma responsável por uma parte específica do fluxo. Isso torna o código mais organizado, fácil de manter e testar. Usamos serviços AWS gerenciados para facilitar o deploy e escalar conforme a demanda, evitando infraestrutura pesada.  
Além disso, a extração textual foi feita com Textract focando em formulários para captar chaves e valores. Depois aplicamos NLP para limpar e preparar os dados para uma camada de refinamento com um modelo LLM, que ajuda a interpretar os dados com mais contexto.  
No fim, uma classificação simples orienta onde a imagem deve ser armazenada no S3, mantendo tudo organizado automaticamente.

## 👩‍💻 Tecnologias Utilizadas 

- Python  
- AWS Lambda  
- Amazon API Gateway  
- Amazon S3  
- Amazon Textract  
- Amazon Bedrock (Nova Pro)  
- NLTK (Natural Language Toolkit)  
- Boto3  
- Regex  

## 🚧 Dificuldades Conhecidas 

- **Regex**: Ajustar expressões para extrair informações específicas (CNPJ, valor, data) foi trabalhoso devido à variação entre notas fiscais.  
- **Prompt Engineering**: Encontrar um prompt que guiasse o LLM a responder de forma objetiva e padronizada exigiu muitos testes.  
- **Configuração das Layers**: Incorporar dependências externas (NLTK, Boto3 com Bedrock) nas layers do Lambda envolveu empacotamento manual e controle de compatibilidade.  
- **API Gateway**: Configurar corretamente o recebimento do corpo da requisição como base64, além do mapeamento correto para a Lambda, exigiu ajustes finos.  

## 📂 Estrutura do Código Fonte 

```
.
├── lambda_function.py
└── service/
    ├── file_classifier_service.py
    ├── nlp_service.py
    ├── refinement_with_llm_service.py
    ├── send_to_s3_service.py
    ├── textract_service.py
    └── unzip_service.py
```

## 🚀 Como Utilizar o Projeto 

### 1. Implantação na AWS Lambda  
Suba o código compactado (.zip) com todas as dependências incluídas ou use um container AWS Lambda.

### 2. Configuração de variáveis de ambiente  
- `REGION`: região AWS (ex: `us-east-1`)  
- `PASTA_1`: nome da pasta no S3 para notas pagas em dinheiro  
- `PASTA_2`: nome da pasta no S3 para demais notas  
- `USE_BEDROCK`: `True` ou `False` para ativar/desativar o uso do LLM  

### 3. Chamada via API Gateway  
Envie um arquivo `.zip` com imagens de notas fiscais em base64 no body da requisição POST.

### 4. Resposta esperada  
JSON com os dados extraídos de cada nota fiscal, incluindo:

```json
{
    "nome_emissor": "<nome-fornecedor>",
    "CNPJ_emissor": "00.000.000/0000-00",
    "endereco_emissor": "<endereco-fornecedor>",
    "CNPJ_CPF_consumidor": "000.000.000-00",
    "data_emissao": "00/00/0000",
    "numero_nota_fiscal": "123456",
    "serie_nota_fiscal": "123",
    "valor_total": "0000.00",
    "forma_pgto": "<dinheiropix/outros>"
}
```
## 👥 Integrantes da Equipe


<table> <tr> <td align="center"><a href="https://github.com/Yastral"><img src="https://avatars.githubusercontent.com/u/202795044?v=4" width="100px;" alt="Yasmin Hossein"/><br /><sub><b>Yasmin Hossein</b></sub></a></td> <td align="center"><a href="https://github.com/Guerreira-money"><img src="https://avatars.githubusercontent.com/u/173907337?v=4" width="100px;" alt="Viviane da Costa"/><br /><sub><b>Viviane da Costa</b></sub></a></td> <td align="center"><a href="https://github.com/barbaradecastro"><img src="https://avatars.githubusercontent.com/u/123840007?v=4" width="100px;" alt="Bárbara de Castro"/><br /><sub><b>Barbara de Castro</b></sub></a></td> <td align="center"><a href="https://github.com/gabriel-cassuriaga"><img src="https://avatars.githubusercontent.com/u/104043845?v=4" width="100px;" alt="João Gabriel Cassuriaga"/><br /><sub><b>João Gabriel C. da Cruz</b></sub></a></td> </tr> </table> 
