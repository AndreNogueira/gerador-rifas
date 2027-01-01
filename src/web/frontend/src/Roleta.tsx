import type { CSSProperties } from "react";

/** Até quantos nomes cabem, legíveis, na roleta; com mais, os nomes passam no ecrã. */
export const MAX_ROLETA = 24;
export const ROLETA_MS = 5000;
const VOLTAS = 2;

const ponto = (raio: number, graus: number) => {
  const a = ((graus - 90) * Math.PI) / 180;
  return `${(raio * Math.cos(a)).toFixed(2)} ${(raio * Math.sin(a)).toFixed(2)}`;
};

/** Três cores à vez; na volta ao princípio não ficam duas iguais lado a lado. */
const cor = (i: number, total: number) => (i > 0 && i === total - 1 && i % 3 === 0 ? 1 : i % 3);

/** A letra que cabe entre o centro e a borda; um nome muito comprido corta-se (o nome inteiro aparece por baixo, quando sai). */
function rotulo(nome: string, total: number): { texto: string; tamanho: number } {
  const letras = [...nome];
  const texto = letras.length > 22 ? `${letras.slice(0, 21).join("")}…` : nome;
  const largura = [...texto].reduce((soma, l) => soma + ((l.codePointAt(0) ?? 0) > 0x2e7f ? 1 : 0.6), 0);
  return { texto, tamanho: Math.min(11, 260 / total, 62 / largura) };
}

/**
 * A roleta (#510): só mostra. `sai` é a posição, em `nomes`, do nome já sorteado, e o ângulo onde ela para calcula-se a partir daí. Parada
 * (`gira` falso) está logo no sítio certo. As cores têm quase a mesma luminosidade, para nunca piscar enquanto gira.
 */
export function Roleta({ nomes, sai, gira }: { nomes: readonly string[]; sai: number; gira: boolean }) {
  const passo = 360 / nomes.length;
  const fim = VOLTAS * 360 - (sai + 0.5) * passo;
  return (
    <div
      className="roleta"
      translate="no"
      data-testid="roleta"
      data-gira={gira}
      style={{ "--fim": `${fim}deg`, "--dura": `${ROLETA_MS}ms` } as CSSProperties}
    >
      <svg viewBox="-100 -100 200 200" aria-hidden="true">
        {nomes.map((nome, i) => {
          const { texto, tamanho } = rotulo(nome, nomes.length);
          return (
            // biome-ignore lint/suspicious/noArrayIndexKey: a posição é o que identifica cada nome (pode haver repetidos)
            <g key={i}>
              {nomes.length === 1 ? (
                <circle r="98" className="fatia-0" />
              ) : (
                <path
                  className={`fatia-${cor(i, nomes.length)}`}
                  d={`M0 0L${ponto(98, i * passo)}A98 98 0 ${passo > 180 ? 1 : 0} 1 ${ponto(98, (i + 1) * passo)}Z`}
                />
              )}
              <text
                transform={`rotate(${(i + 0.5) * passo - 90})`}
                x="84"
                dy="0.35em"
                fontSize={tamanho}
                textAnchor="end"
              >
                {texto}
              </text>
            </g>
          );
        })}
        <circle r="9" className="eixo" />
      </svg>
    </div>
  );
}
