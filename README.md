# ScriptLimpezaDeDuplicados

# Auditor e Limpador de Arquivos Duplicados em Rede DFS

Script em Python desenvolvido para realizar auditoria, varredura e limpeza segura de arquivos duplicados em ambientes de rede corporativa (estruturas DFS). A ferramenta lê os diretórios, calcula hashes de conteúdo para garantir a identidade exata dos arquivos e gera um relatório detalhado na Área de Trabalho.

## Recursos Principais

* **Varredura em Rede DFS:** Navega por caminhos de rede mapeados para identificar redundâncias de armazenamento.
* **Verificação por Hash:** Utiliza o algoritmo MD5 baseado na leitura binária do conteúdo dos arquivos para evitar falsos positivos.
* **Modo de Simulação (`DRY_RUN`):** Executa o processo de auditoria de forma segura, gerando um relatório sem apagar fisicamente nenhum arquivo do servidor.
* **Relatório Automatizado:** Cria um arquivo de texto (`relatorio_limpeza.txt`) estruturado com os grupos identificados, separando o que será mantido e o que está marcado para exclusão, além de listar arquivos não encontrados.

## Pré-requisitos

* Python 3.x instalado no ambiente de execução.
* Permissões de leitura (e escrita, caso vá desativar o modo simulação) nos diretórios de rede DFS alvo.

## Como Usar

1. Clone este repositório ou baixe o script em sua máquina/servidor.
2. Abra o arquivo de código e configure os caminhos de diretório desejados, além de ajustar a variável de segurança conforme sua necessidade:
3. Abra o console e digite "python LimpezaDeDuplicados.py"
   ```python

   # True para apenas gerar o relatório (Recomendado para primeira execução)
   # False para habilitar a exclusão real dos arquivos duplicados
   DRY_RUN = True
