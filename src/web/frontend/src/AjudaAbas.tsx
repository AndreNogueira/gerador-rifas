import { useI18n } from "./i18n";
import { Icone, type NomeIcone } from "./icones";
import { Ligacao, useLocalizacao } from "./rota";

/**
 * As páginas da secção «Ajuda» (as mesmas do menu do cabeçalho: tutorial, vídeo, perguntas frequentes e os guias «como
 * fazer»): juntas aqui para as abas no topo de cada uma mostrarem que são uma só secção coerente, não páginas soltas.
 */
export const PAGINAS_AJUDA: readonly { para: string; chave: string; icone: NomeIcone }[] = [
  { para: "/tutorial", chave: "tut_titulo", icone: "livro" },
  { para: "/video", chave: "mi_video", icone: "video" },
  { para: "/perguntas-frequentes", chave: "web_faq", icone: "pergunta" },
  { para: "/como-fazer", chave: "web_comofazer_titulo", icone: "lista" },
];

/** As abas no topo do tutorial, do vídeo, das perguntas frequentes e do índice de guias. */
export function AjudaAbas() {
  const { t } = useI18n();
  const caminho = useLocalizacao().split("?")[0];
  return (
    <nav className="abas-ajuda" aria-label={t("m_ajuda")} data-testid="ajuda-abas">
      {PAGINAS_AJUDA.map((p) => (
        <Ligacao
          key={p.para}
          para={p.para}
          aria-current={caminho === p.para ? "page" : undefined}
          data-testid={`ajuda-aba-${p.para.slice(1)}`}
        >
          <Icone nome={p.icone} tamanho={16} />
          {t(p.chave).replace(/…$/, "")}
        </Ligacao>
      ))}
    </nav>
  );
}
