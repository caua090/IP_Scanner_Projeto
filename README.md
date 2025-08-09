# 📡 IP Scanner Paralelo em Python

Este é um **scanner de rede** simples feito em Python que verifica quais endereços IP estão ativos dentro de um intervalo. 
Ele utiliza **execução paralela com threads**, tornando a varredura muito mais rápida do que a abordagem sequencial.

## 🚀 Funcionalidades
- Verifica todos os IPs de **1 a 255** em uma sub-rede.
- Funciona tanto em **Windows** quanto em **Linux/Mac** (detecção automática de parâmetro `ping`).
- Executa verificações em **paralelo** com até 50 threads simultâneas.
- Exibe IPs ativos e inativos em tempo real.

## 📦 Requisitos
- **Python 3.6+**
- Permissão para executar o comando `ping` no sistema.

## 📂 Estrutura do Projeto
```
Ip_scanner.py   # Código principal do scanner
README.md       # Documentação do projeto
```

## 🖥️ Como Usar
1. Salve o arquivo `Ip_scanner.py`.
2. No terminal, execute:
   ```bash
   python Ip_scanner.py <IP_base>
   ```
   Onde `<IP_base>` é a parte inicial do IP da rede que deseja escanear.

### Exemplos:
- **Linux/Mac:**
  ```bash
  python Ip_scanner.py 192.168.0
  ```
- **Windows:**
  ```bash
  python Ip_scanner.py 192.168.1
  ```

Isso verificará todos os IPs de `192.168.0.1` a `192.168.0.255` ou `192.168.1.1` a `192.168.1.255`.

## 📜 Exemplo de Saída
```
192.168.0.1 está ativo
192.168.0.2 não está ativo
192.168.0.3 está ativo
...
```

## ⚙️ Como Funciona
1. Recebe o IP base como argumento.
2. Gera a lista de IPs finais de `1` a `255`.
3. Detecta automaticamente o sistema operacional e ajusta o parâmetro do `ping`.
4. Usa `ThreadPoolExecutor` para enviar múltiplos pings ao mesmo tempo.
5. Exibe os resultados assim que as respostas chegam.

## 📌 Observações
- A ordem dos resultados pode variar, pois o scanner executa em paralelo.
- Para redes maiores ou mais complexas, recomenda-se usar ferramentas como **Nmap**.
- No Windows, pode ser necessário executar o terminal como administrador para melhores resultados.

## 🛠 Melhorias Futuras
- Adicionar tempo de resposta (latência) na saída.
- Exportar IPs ativos para um arquivo `.txt`.
- Permitir escolha do intervalo de IPs.
- Interface gráfica simples.

📍 **Autor:** Cauã Marcelino 
📅 **Versão:** 1.0 
