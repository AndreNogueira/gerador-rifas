import { useEffect, useState } from "react";
import { AjudaAbas } from "./AjudaAbas";
import { api, type PerguntaFrequente } from "./api";
import { useI18n } from "./i18n";
import { Back } from "./paginas";
import { textoDoErro } from "./rede";

function mostrar(el: HTMLDetailsElement | null) {
  if (!el) return;
  el.open = true;
  el.scrollIntoView?.({ block: "start" });
}

/** `/perguntas-frequentes`: perguntas e respostas reais sobre o serviço (gratuito, ficheiros, limites, QR, sorteio…), na língua
 * escolhida, num acordeão `<details>`/`<summary>` (como a galeria: `Galeria.tsx`). O servidor põe o mesmo texto no HTML estático. */
export function Faq() {
  const { lingua, t } = useI18n();
  const [perguntas, setPerguntas] = useState<PerguntaFrequente[] | null>(null);
  const [erro, setErro] = useState("");
  // biome-ignore lint/correctness/useExhaustiveDependencies: as perguntas pedem-se de novo quando a língua muda
  useEffect(() => {
    let ativo = true;
    setPerguntas(null);
    setErro("");
    api
      .faq()
      .then((d) => ativo && setPerguntas(d.perguntas))
      .catch((e: unknown) => ativo && setErro(textoDoErro(e, t)));
    return () => {
      ativo = false;
    };
  }, [lingua]);
  return (
    <div className="pagina">
      <AjudaAbas />
      <article className="cartao texto-pagina faq" data-testid="faq">
        <h1>{t("web_faq")}</h1>
        {erro && <p role="alert">{erro}</p>}
        {!perguntas && !erro && <p aria-busy="true">…</p>}
        {perguntas && (
          <div className="faq-lista">
            {perguntas.map((p) => (
              <details
                key={p.pergunta}
                id={p.id || undefined}
                // quem vem por uma ligação à pergunta (`#id`) encontra-a aberta e à vista
                ref={p.id && window.location.hash === `#${p.id}` ? mostrar : undefined}
              >
                <summary>{p.pergunta}</summary>
                <p>{p.resposta}</p>
                {p.fonte && (
                  <p>
                    <a href={p.fonte.para} target="_blank" rel="noopener noreferrer">
                      {p.fonte.texto}
                    </a>
                  </p>
                )}
              </details>
            ))}
          </div>
        )}
        <Back />
      </article>
    </div>
  );
}
