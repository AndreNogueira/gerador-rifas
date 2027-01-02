import { type ReactNode, useEffect, useState } from "react";

/**
 * Um grupo que começa fechado (#571). `abrir`: há lá dentro algo preenchido, com erro ou que acabou de fazer sentido, e o grupo abre-se
 * sozinho; a pessoa pode sempre abri-lo e fechá-lo. O conteúdo está sempre na página (só escondido), para nada se perder ao fechar.
 */
export function Recolhido({
  rotulo,
  abrir,
  testid,
  children,
}: {
  rotulo: string;
  abrir: boolean;
  testid: string;
  children: ReactNode;
}) {
  const [aberto, setAberto] = useState(abrir);
  useEffect(() => {
    if (abrir) setAberto(true);
  }, [abrir]);
  return (
    <details
      className="recolhido"
      data-testid={testid}
      open={aberto}
      onToggle={(e) => setAberto(e.currentTarget.open)}
    >
      <summary>{rotulo}</summary>
      <div className="recolhido-corpo">{children}</div>
    </details>
  );
}
