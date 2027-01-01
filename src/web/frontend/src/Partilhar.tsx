import { useState } from "react";
import { useDialogos } from "./dialogos";
import { GUIAS } from "./Guia";
import { useI18n } from "./i18n";
import { Icone } from "./icones";
import { useMenuFlutuante } from "./menu";
import { comPrefixo, useLocalizacao } from "./rota";

/**
 * As páginas que «Partilhar» dá a conhecer tal como estão, além dos guias: as que o Google pode indexar (`seo.ROTAS`; um teste confere). Fica de
 * fora «/criar», que é de quem está a fazer a sua rifa: a página inicial apresenta-a melhor.
 */
const PAGINAS_PARTILHAVEIS = [
  "/",
  "/tutorial",
  "/video",
  "/sobre",
  "/api-publica",
  "/sorteio",
  "/precario",
  "/editor",
  "/calculadora-de-rifa",
  "/calendario-de-atividades",
  "/cartaz",
  "/cartela-de-rifa",
  "/quadro-de-numeros",
  "/mapa-de-mesas",
  "/crachas-e-certificados",
  "/folhas-de-organizacao",
  "/cartoes-de-bingo",
  "/blog",
  "/como-usar-o-gerador-de-rifas",
  "/desenhar-rifa-sem-programas",
  "/modelos-de-rifa-sem-canva",
  "/numerar-milhares-de-rifas",
  "/rifas-com-logotipo-e-cores",
  "/calcular-o-preco-da-rifa",
  "/rifas-com-codigo-qr",
  "/sorteio-de-rifa-sem-suspeitas",
  "/gerador-de-rifas-sem-conta",
  "/modelos-de-rifa",
  "/como-fazer",
  "/glossario-de-rifas",
  "/perguntas-frequentes",
  "/termos",
  "/privacidade",
  "/contacto",
  "/changelog",
];

/** A página que se partilha a partir de `local` («/sorteio?s=abc»): ela própria se for pública, senão a inicial. Nunca leva parâmetros. */
export function paginaParaPartilhar(local: string): string {
  const caminho = local.split(/[?#]/)[0] ?? "/";
  return PAGINAS_PARTILHAVEIS.includes(caminho) || GUIAS[caminho] ? caminho : "/";
}

/** Igual para toda a gente: só diz ao painel («Campanhas») que a visita veio de uma partilha. */
const ETIQUETA = "?utm_source=partilha";

/**
 * O endereço que se partilha: a página na língua em que se está (`/en`, `/ja/sorteio`…); o português não leva prefixo. Só o da página inicial
 * leva a etiqueta; o das páginas de dentro e o do resultado do sorteio (`conteudo`) ficam limpos.
 */
export function enderecoParaPartilhar(origem: string, lingua: string | null, local = "/"): string {
  const pagina = paginaParaPartilhar(local);
  return `${origem}${comPrefixo(pagina, lingua)}${pagina === "/" ? ETIQUETA : ""}`;
}

export interface LigacaoDePartilha {
  id: "whatsapp" | "telegram" | "facebook" | "email";
  nome: string;
  href: string;
}

/**
 * As ligações de partilha: ligações simples para o próprio serviço de cada rede, sem scripts de terceiros nem rastreio (a política de
 * privacidade diz «quase nenhum dado»). O texto e o endereço vão no URL; nada sai daqui até alguém carregar numa delas.
 */
export function ligacoesDePartilha(url: string, texto: string, assunto: string): LigacaoDePartilha[] {
  const u = encodeURIComponent(url);
  const t = encodeURIComponent(texto);
  return [
    {
      id: "whatsapp",
      nome: "WhatsApp",
      href: `https://wa.me/?text=${encodeURIComponent(`${texto} ${url}`)}`,
    },
    { id: "telegram", nome: "Telegram", href: `https://t.me/share/url?url=${u}&text=${t}` },
    { id: "facebook", nome: "Facebook", href: `https://www.facebook.com/sharer/sharer.php?u=${u}` },
    {
      id: "email",
      nome: "E-mail",
      href: `mailto:?subject=${encodeURIComponent(assunto)}&body=${encodeURIComponent(`${texto}\n\n${url}`)}`,
    },
  ];
}

/**
 * O botão «Partilhar»: abre uma lista curta (partilha do telemóvel/computador quando o browser a tem, WhatsApp, Telegram, Facebook, e-mail
 * e copiar a ligação) para dar a conhecer o gerador a outras associações, escolas e comissões de festas. Está no cabeçalho (`variante="topo"`,
 * bem à vista, com a lista num painel flutuante), depois de gerar, no cartão dos ficheiros (`variante="cartao"`, com uma frase a convidar), e na
 * página inicial (`variante="pagina"`: as mesmas opções já abertas, lado a lado). O do cabeçalho partilha a página em que se está. Com `conteudo`
 * (`variante="resultado"`, no sorteio) partilha-se essa ligação e esse texto, com o rótulo próprio no botão.
 */
export function Partilhar({
  variante,
  aoEscolher,
  conteudo,
}: {
  variante: "topo" | "cartao" | "menu" | "pagina" | "resultado";
  aoEscolher?: () => void;
  conteudo?: { rotulo: string; assunto: string; texto: string; url: string };
}) {
  const { t, lingua } = useI18n();
  const { aviso } = useDialogos();
  const menu = useMenuFlutuante("dir");
  const [abertoCartao, setAbertoCartao] = useState(false);
  const flutuante = variante === "topo";
  const aberto = flutuante ? menu.aberto : abertoCartao;
  const fechar =
    variante === "menu" || variante === "pagina"
      ? (aoEscolher ?? (() => {}))
      : flutuante
        ? menu.fechar
        : () => setAbertoCartao(false);
  const local = useLocalizacao();
  const pagina = variante === "topo" || variante === "menu" ? paginaParaPartilhar(local) : "/";
  const url = conteudo?.url ?? enderecoParaPartilhar(window.location.origin, lingua, pagina);
  // numa página de dentro, o texto é o título dela; na inicial, a frase que apresenta o gerador
  const titulo = pagina === "/" ? "" : document.title;
  const texto = conteudo?.texto ?? (titulo || t("web_partilhar_texto"));
  const assunto = conteudo?.assunto ?? (titulo || t("app_nome"));
  const rotulo = conteudo?.rotulo ?? t("web_partilhar");
  const nativa = typeof navigator !== "undefined" && typeof navigator.share === "function";

  const partilharNativa = async () => {
    try {
      await navigator.share({ title: assunto, text: texto, url });
      fechar();
    } catch {
      /* o utilizador fechou a janela de partilha: não é um erro */
    }
  };
  const copiar = async () => {
    try {
      await navigator.clipboard.writeText(url);
      aviso(t("web_ligacao_copiada"), "aviso");
    } catch {
      aviso(url, "aviso");
    }
    fechar();
  };

  const itens = (
    <>
      {nativa && (
        <li>
          <button type="button" onClick={() => void partilharNativa()} data-testid="partilhar-nativa">
            <span className="rede-icone rede-nativa" aria-hidden="true">
              <Icone nome="partilhar" tamanho={18} />
            </span>
            {t("web_partilhar")}…
          </button>
        </li>
      )}
      {ligacoesDePartilha(url, texto, assunto).map((l) => (
        <li key={l.id}>
          <a
            href={l.href}
            target="_blank"
            rel="noopener noreferrer"
            onClick={fechar}
            data-testid={`partilhar-${l.id}`}
          >
            <span className={`rede-icone rede-${l.id}`} aria-hidden="true">
              <Icone nome={l.id} tamanho={18} />
            </span>
            {l.nome}
          </a>
        </li>
      ))}
      <li>
        <button type="button" onClick={() => void copiar()} data-testid="partilhar-copiar">
          <span className="rede-icone rede-copiar" aria-hidden="true">
            <Icone nome="copiar" tamanho={18} />
          </span>
          {t("web_copiar_ligacao")}
        </button>
      </li>
    </>
  );
  const lista = (
    <ul
      id={`partilhar-lista-${variante}`}
      ref={flutuante ? menu.refPainel : undefined}
      className={`partilhar-lista${flutuante ? " painel-flutuante" : ""}`}
      style={flutuante ? menu.estilo : undefined}
      aria-label={rotulo}
    >
      {itens}
    </ul>
  );

  // dentro do menu «hambúrguer»: as mesmas opções, já abertas, como linhas do menu
  if (variante === "menu")
    return (
      <>
        <li className="menu-titulo" role="presentation">
          {t("web_partilhar")}
        </li>
        {itens}
      </>
    );

  // na página inicial: as mesmas opções já à vista, sem botão para as abrir
  if (variante === "pagina")
    return (
      <div className="partilhar partilhar-pagina" data-testid="partilhar-pagina">
        {lista}
      </div>
    );

  return (
    <div className={`partilhar partilhar-${variante}`} data-testid={`partilhar-${variante}`}>
      {variante === "cartao" && <p className="partilhar-chamada">{t("web_partilhar_chamada")}</p>}
      <button
        type="button"
        ref={flutuante ? menu.refBotao : undefined}
        className={flutuante ? "partilhar-botao" : "botao secundario"}
        aria-expanded={aberto}
        aria-controls={`partilhar-lista-${variante}`}
        onClick={flutuante ? menu.alternar : () => setAbertoCartao((a) => !a)}
        data-testid={`partilhar-abrir-${variante}`}
      >
        <Icone nome="partilhar" />
        <span className="partilhar-texto">{rotulo}</span>
      </button>
      {aberto && lista}
    </div>
  );
}
