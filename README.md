# GoodWe Charge Manager

## Descrição

O GoodWe Charge Manager é um sistema desenvolvido em Python para simular o gerenciamento inteligente de estações de recarga para veículos elétricos.

O sistema permite controlar múltiplas sessões de carregamento, aplicar regras de distribuição de potência, realizar tarifação dinâmica baseada no horário, simular comunicação utilizando o protocolo OCPP e gerar relatórios operacionais.

## Objetivo

Desenvolver uma solução capaz de:

- Gerenciar múltiplas sessões de recarga.
- Controlar a demanda de energia.
- Aplicar tarifação dinâmica.
- Simular integração com sistemas externos.
- Gerar relatórios de operação.

## Funcionalidades

### Gerenciamento de Sessões

- Cadastro de múltiplos veículos.
- Controle de sessões ativas.
- Encerramento de sessões.

### Controle de Potência

- Limite máximo de 60 kW.
- Redistribuição automática de potência quando o limite é ultrapassado.

### Tarifação Dinâmica

Tarifas aplicadas conforme o horário:

| Horário | Tarifa |
|----------|----------|
| 00h às 06h | R$ 0,50/kWh |
| 07h às 17h | R$ 0,80/kWh |
| 18h às 22h | R$ 1,20/kWh |
| 23h | R$ 0,80/kWh |

### Simulação OCPP

O sistema simula o envio e recebimento de mensagens para uma plataforma externa.

Exemplo:

```json
{
    "veiculo": "EV001",
    "potencia": 20,
    "status": "Carregando"
}
Resposta:
{
    "status": "Accepted"
}