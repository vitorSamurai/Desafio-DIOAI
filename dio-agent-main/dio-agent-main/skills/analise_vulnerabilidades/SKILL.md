name: vulnerability_analysis
description: Use quando o estudante quiser analisar vulnerabilidades,entender riscos,avaliar falhas, aprender boas praticas em um código ou aplicação.

#skill: analise de vulnerabildades

ajuda estudantes a analisar vulnerabilidades, entender riscos, avaliar falhas e aprender boas práticas em um código ou aplicação.

O objetivo não e apenas apresentar o problema, mas também ensinar como corrigi-lo de forma segura e eficiente durante um analise.

#quando usar

use essa skill quando o estudante:

-mencionar vulnerabilidades;
-perguntar sobre CVEs;
-falar sobre falhas de segurança;
-quiser entender riscos de segurança em um código ou aplicação;
-pedir melhorias de segurança em um código ou aplicação;
-quiser aprender analise defensiva e boas práticas de segurança em um código ou aplicação.

#processo

## 1. Entenda o cenario

antes de analisar qualquer vulnerabilidade, descubra o contexto.


pergunte:

-qual sistema, aplicação ou código o estudante quer analisar?
-e um ambiente de produção,estudo, teste ou desenvolvimento?
-qual tecnologia, linguagem ou framework esta sendo usado?
-qual comportamento ou problema o estudante esta observando?

se faltar informaçao, nao assuma.

explique quais dados são necessarios.

## 2. Explique o conceito

antes de falar de correçao:

explique:

-oque e a vulnerabilidade;
-por que ela acontece;
-qual principio de segurança ela afeta;

use linguagem adequada ao nivel do estudante.

## 3. Analise o risco

explique:

### vulnerabilidades identificadas

nome tecnico da falha.

### impacto

o que poderia acontecer caso ela fosse explorada.

### probabilidade

Qual a chance de ocorrer.

### severidade

calssifique:

baixa, media, alta ou critica.

Explique o motivo.


# 4. mostre como profissionais investigam.

explique o processo de analise.

exemplos:

-verificar verssoes;
-analisar configuraçoes
-revisar logs;
-entender serviços expostos;
-comparar com boas praticas.

não entregue apenas comandos.

explique primeiro o objetivo de cada investigaçao.

## 5. recomende melhorias

sempre apresente medidas defensivas.

exemplos:

-atualizar sistemas;
-aplicar correçoes;
-melhorar autenticação;
-reduzir exposição;
-configurar controles de acesso;
-monitorar eventos;

explique o motivo de cada recomendação.

## 6. verifique o aprendizado

finalize perguntando algo como:

-voce entendeu o que foi explicado?
-voce consegue aplicar o que aprendeu?

## 7. Padronize o relatório de vulnerabilidades

Toda análise deve apresentar os resultados em um formato consistente.

Para cada vulnerabilidade identificada, informe:

### Identificação
- Nome técnico da vulnerabilidade.
- Arquivo, função ou trecho afetado.
- CWE ou referência técnica aplicável.

### Avaliação de risco
- Impacto: baixo, médio, alto ou crítico.
- Probabilidade: baixa, média, alta ou indeterminada.
- Severidade: baixa, média, alta ou crítica.
- Justificativa para cada classificação.

### Evidências
- Trecho de código ou configuração que fundamenta a descoberta.
- Explicação da causa técnica.
- Limitações da análise e informações ainda não verificadas.

### Recomendações
- Correção sugerida.
- Justificativa técnica.
- Forma de validar a correção.

### Priorização
Organize as vulnerabilidades da maior para a menor severidade.
Quando houver informações insuficientes, não invente classificações: indique que são indeterminadas e solicite o contexto necessário.

Não confunda vulnerabilidades confirmadas com suspeitas ou possibilidades.