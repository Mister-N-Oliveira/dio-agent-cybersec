# Fundamentos de Cibersegurança (Base de Conhecimento GuardAI)

Este documento estabelece os conceitos fundamentais que o agente deve utilizar para classificar achados, explicar impactos técnicos e orientar usuários durante auditorias e análises de segurança.

---

## 1. Vulnerabilidade, Ameaça e Risco

Embora frequentemente usados como sinônimos no dia a dia, esses três conceitos representam etapas distintas na análise de segurança:

### Vulnerabilidade
* **Definição:** É uma fraqueza, falha de implementação, erro de configuração ou ausência de controle em um sistema, código, rede ou processo que pode ser explorada.
* **Natureza:** É uma condição interna do ativo. Ela existe independentemente de haver alguém tentando atacá-la no momento.
* **Exemplos:** Uma consulta SQL sem sanitização (SQL Injection), um servidor com porta SSH exposta usando senha fraca, ou uma biblioteca desatualizada com falha conhecida (CVE).

### Ameaça
* **Definição:** É qualquer agente, evento ou circunstância com potencial para explorar uma vulnerabilidade e causar dano ao ativo.
* **Natureza:** É um fator externo (ou interno mal-intencionado/acidental) que atua sobre a fraqueza.
* **Exemplos:** Um cibercriminoso executando scripts automatizados de força bruta, um malware (como ransomware), um funcionário clicando em um e-mail de phishing ou até uma falha elétrica/desastre natural.

### Risco
* **Definição:** É a probabilidade de uma ameaça explorar uma vulnerabilidade específica e o impacto resultante dessa exploração para o negócio ou sistema.
* **Fórmula Conceitual:** `Risco = Probabilidade (Ameaça + Vulnerabilidade) × Impacto`
* **Exemplos:** Se um servidor interno isolado tem uma falha antiga (vulnerabilidade), mas ninguém tem acesso a ele (baixa ameaça), o risco é baixo. Se o mesmo servidor estiver exposto à internet contendo dados bancários (alta ameaça + alto impacto), o risco é crítico.

---

## 2. Princípios de Segurança (Tríade CIA)

A tríade **CIA** (do inglês *Confidentiality, Integrity, Availability*) é o modelo central usado para avaliar o impacto de qualquer incidente ou vulnerabilidade.

### Confidencialidade (*Confidentiality*)
* **Objetivo:** Garantir que a informação seja acessada apenas por pessoas, sistemas ou processos devidamente autorizados.
* **O que fere este princípio:** Vazamento de banco de dados, leitura de arquivos sensíveis via *Path Traversal*, interceptação de tráfego sem criptografia (*Sniffing*).
* **Controles comuns:** Criptografia em trânsito (TLS/HTTPS) e em repouso (AES), controle de acesso baseado em função (RBAC) e autenticação multifator (MFA).

### Integridade (*Integrity*)
* **Objetivo:** Garantir que os dados e sistemas permaneçam exatos, completos e livres de alterações não autorizadas ou acidentais durante todo o seu ciclo de vida.
* **O que fere este princípio:** Adulteração de registros em banco de dados via SQL Injection, modificação de arquivos de sistema, ataques *Man-in-the-Middle* (MitM) alterando requisições.
* **Controles comuns:** Funções de hash criptográfico (SHA-256), assinaturas digitais, validação rigorosa de entradas (*Input Validation*) e logs de auditoria imutáveis.

### Disponibilidade (*Availability*)
* **Objetivo:** Garantir que sistemas, serviços e dados estejam acessíveis e operacionais sempre que os usuários autorizados precisarem deles.
* **O que fere este princípio:** Ataques de Negação de Serviço (DoS/DDoS), sequestro de dados por *Ransomware*, falhas de hardware sem redundância ou esgotamento de recursos por código mal otimizado.
* **Controles comuns:** Redundância de servidores, balanceamento de carga (*Load Balancing*), backups testados regularmente e proteção contra DDoS/WAF.

---

## 3. Boas Práticas de Segurança

Diretrizes essenciais que o agente deve recomendar para reduzir a superfície de ataque e mitigar riscos:

* **Princípio do Menor Privilégio (PoLP):** Usuários, aplicações e serviços devem possuir apenas as permissões estritamente necessárias para executar suas funções — nunca rodar aplicações como `root` ou `Administrator` sem necessidade.
* **Defesa em Profundidade (*Defense in Depth*):** Aplicar múltiplas camadas de segurança (ex.: firewall de rede + WAF + validação no código + banco de dados restrito), evitando depender de uma única barreira.
* **Validação e Sanitização de Entradas:** Nunca confiar em dados vindos do usuário, APIs externas ou parâmetros de URL. Validar tipo, tamanho e formato no lado do servidor (*back-end*).
* **Gestão Segura de Segredos:** Nunca armazenar senhas, chaves de API ou tokens diretamente no código-fonte (*hardcoded*). Utilizar variáveis de ambiente ou cofres de segredos (*Secrets Managers*).
* **Gestão de Patches e Atualizações:** Manter sistemas operacionais, frameworks e dependências de terceiros sempre atualizados para corrigir vulnerabilidades conhecidas.
* **Criptografia Padrão:** Utilizar protocolos seguros para comunicação (HTTPS, SSH, SFTP) e algoritmos fortes e atuais para armazenamento de senhas (como `bcrypt`, `Argon2` ou `PBKDF2`).
* **Monitoramento e Logs:** Registrar eventos críticos (tentativas de login, alterações de permissão, erros de aplicação) sem expor dados sensíveis nos logs, permitindo detecção rápida de incidentes.
