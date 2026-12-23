import { Suspense, useEffect, useState } from "react";
import { Anuncio } from "./Anuncio";
import { AvisoCookies } from "./AvisoCookies";
import { AvisoSessao } from "./AvisoSessao";
import { adiantarCatalogo, api, type Publico } from "./api";
import { Blog } from "./Blog";
import { BotaoTopo } from "./BotaoTopo";
import { Cabecalho } from "./Cabecalho";
import { Changelog } from "./Changelog";
import { Comentarios, DeixarComentario } from "./Comentarios";
import { iniciarDesempenho } from "./desempenho";
import { ProvedorDialogos, useDialogos } from "./dialogos";
import { registarEcra } from "./ecra";
import { Faq } from "./Faq";
import { useFormulario } from "./formulario";
import { Glossario } from "./Glossario";
import { GUIAS, Guia } from "./Guia";
import { IndiceBlog } from "./IndiceBlog";
import { IndiceGuias } from "./IndiceGuias";
import { useI18n } from "./i18n";
import { Landing } from "./Landing";
import { LimiteDeErro } from "./LimiteDeErro";
import { NaoEncontrada } from "./NaoEncontrada";
import { PaginaTexto } from "./PaginaTexto";
import { ReportarProblema } from "./Problema";
import { About, Api, Tutorial, Video } from "./paginas";
import { preguicoso } from "./preguicoso";
import { registarServiceWorker } from "./pwa";
import { Ligacao, useLocalizacao } from "./rota";
import { ProvedorSessao, useSessao } from "./sessao";
import { useTema, useVisual } from "./tema";

// carregam-se à parte, só quando se abre a página (ver `preguicoso.ts`): o painel do dono, o editor de templates, o sorteio
// e a própria ferramenta (desde o B5b "/" é a landing — nunca precisa do código do gerador; issue #225)
const Gerador = preguicoso(() => import("./Gerador").then((m) => ({ default: m.Gerador })));
const Admin = preguicoso(() => import("./Admin").then((m) => ({ default: m.Admin })));
const Editor = preguicoso(() => import("./Editor").then((m) => ({ default: m.Editor })));
const Sorteio = preguicoso(() => import("./Sorteio").then((m) => ({ default: m.Sorteio })));
const Precario = preguicoso(() => {
  adiantarCatalogo(); // em paralelo com o ficheiro da página, não depois dele
  return import("./Precario").then((m) => ({ default: m.Precario }));
});
const Calculadora = preguicoso(() => import("./Calculadora").then((m) => ({ default: m.Calculadora })));
const CalendarioAtividades = preguicoso(() =>
  import("./CalendarioAtividades").then((m) => ({ default: m.CalendarioAtividades })),
);
const Cartaz = preguicoso(() => import("./Cartaz").then((m) => ({ default: m.Cartaz })));

/** Páginas com título fixo: «Changelog» é um nome e o painel é só em português. Os Termos, a Privacidade e o Contacto põem o título que o servidor
 * entrega, já na língua escolhida (ver PaginaTexto). */
const FIXED_TITLES_PT: Record<string, string> = {
  "/changelog": "Changelog",
  "/api-publica": "API",
  "/admin": "Painel",
};

// O título de "/sobre" nas línguas em que o nome sozinho era curto demais (seo.py::_ABOUT_CLAUSE tem a mesma lista).
const ABOUT_CLAUSE: Record<string, string> = {
  pt: "Gratuito e privado",
  "pt-br": "Gratuito e privado",
  en: "Free and private",
  de: "Kostenlos und privat",
  nl: "Gratis en privé",
};

// A palavra "Tutorial" sozinha dava um <title> curto demais (seo.py::_TUTORIAL_CLAUSE tem a mesma lista; mudar aqui também lá).
const TUTORIAL_CLAUSE: Record<string, string> = {
  pt: "Passo a passo",
  "pt-br": "Passo a passo, do zero",
  en: "Step by step",
  es: "Paso a paso",
  fr: "Pas à pas",
  de: "Schritt für Schritt",
  it: "Passo dopo passo",
  nl: "Stap voor stap",
  pl: "Krok po kroku",
  sv: "Steg för steg",
  cs: "Krok za krokem",
  ro: "Pas cu pas",
  el: "Βήμα προς βήμα",
  ru: "Шаг за шагом",
  tr: "Adım adım",
  zh: "分步指南",
  ja: "手順ごとのガイド",
  ko: "단계별 안내",
  hi: "चरण-दर-चरण",
  ca: "Pas a pas",
  uk: "Крок за кроком",
  id: "Langkah demi langkah",
  vi: "Từng bước",
};

/** Os caminhos que têm página própria (fora dos guias, em `GUIAS`): o mesmo conjunto do `switch` abaixo. Um caminho
 * fora daqui (e que não seja "/") é um 404 a sério, nunca o gerador silenciosamente. */
const KNOWN_PATHS = [
  "/criar",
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
  "/como-fazer",
  "/glossario-de-rifas",
  "/perguntas-frequentes",
  "/blog",
  "/blog-em-breve",
  "/comentarios",
  "/opiniao",
  "/reportar-problema",
  "/changelog",
  "/termos",
  "/privacidade",
  "/contacto",
  "/admin",
];

function Application() {
  const [tema, mudarTema] = useTema();
  const [visual, mudarVisual] = useVisual();
  const [versao, setVersao] = useState("");
  const [publico, setPublico] = useState<Publico>({
    donativo_url: "",
    contacto: false,
    qr: false,
    anuncios_cliente: "",
    anuncios_slot: "",
    partilha_editor: false,
    problemas: false,
    responsavel: "",
  });
  const caminho = useLocalizacao().split("?")[0] ?? "/";
  const { sessao } = useSessao();
  const { t, lingua, falhasDaLingua } = useI18n();
  const { aviso } = useDialogos();
  // mudar de língua falhou: fica-se na que estava (com tudo o que se escreveu) e diz-se porquê
  // biome-ignore lint/correctness/useExhaustiveDependencies: um aviso por falha, não por cada `t` novo
  useEffect(() => {
    if (falhasDaLingua) aviso(t("web_erro_rede"), "erro");
  }, [falhasDaLingua]);
  // o formulário vive aqui para não se perder ao ir ao tutorial e voltar; o cálculo (pedido pesado ao servidor) só
  // interessa em "/criar" — nas outras páginas (a landing incluída) era o pedido mais longo da carga, sem uso nenhum
  // (issue #225, M7.lcp.formulario_calcula_fora_do_criar)
  const formulario = useFormulario(sessao, caminho === "/criar");

  // o título de "/criar" («Gerador de Rifas: bilhetes numerados em PDF do seu Canva») não vem de `/api/textos`
  // (vive em `seo_textos`, de propósito fora dali: ver `app.py`); pede-se à parte na língua escolhida, o mesmo que o
  // servidor já põe no HTML estático (sem isto o <title> ficava só «Gerador de Rifas» depois de montar — regressão
  // de SEO: `App.tsx` não tinha entrada para "/criar" no mapa de títulos). A página inicial "/" (a landing, desde o
  // B5b) já tem o título normal via `/api/textos` (`web_lp_nome`), no mapa `traduzidas` abaixo.
  const [tituloInicial, setTituloInicial] = useState("");
  // biome-ignore lint/correctness/useExhaustiveDependencies: pede-se de novo quando a língua muda
  useEffect(() => {
    let ativo = true;
    api
      .tituloInicial()
      .then((r) => ativo && setTituloInicial(r.titulo))
      .catch(() => undefined); // sem isto o separador só fica com o nome da app, nunca em branco
    return () => {
      ativo = false;
    };
  }, [lingua]);

  // "/criar" tem o seu próprio efeito (precisa de `tituloInicial`, que chega à parte, async); um efeito SÓ seu para
  // as outras páginas nunca lhe tocarem o título quando `tituloInicial` chega (nem sequer corre nessa altura).
  useEffect(() => {
    if (caminho === "/criar") document.title = tituloInicial || t("app_nome"); // enquanto não chega, o nome (nunca em branco)
  }, [caminho, tituloInicial, t]);

  // o título do separador das outras páginas (o servidor já entrega o certo em português para quem não corre JS)
  useEffect(() => {
    if (caminho === "/criar") return; // o efeito acima trata-a
    const nome = t("app_nome");
    const traduzidas: Record<string, string> = {
      "/": t("web_lp_nome"),
      "/tutorial": `${t("tut_titulo")} — ${TUTORIAL_CLAUSE[lingua] ?? TUTORIAL_CLAUSE.en}`,
      "/video": lingua === "pt-br" ? "Tutorial em vídeo" : t("mi_video"),
      "/sobre": ABOUT_CLAUSE[lingua]
        ? `${t("mi_sobre").replace(/…$/, "")} — ${ABOUT_CLAUSE[lingua]}`
        : t("mi_sobre"),
      "/sorteio": t("web_sorteio"),
      "/editor": t("web_editor"),
      "/como-fazer": lingua === "pt-br" ? `${t("web_comofazer_titulo")} grátis` : t("web_comofazer_titulo"),
      "/perguntas-frequentes": t("web_faq"),
      "/blog": t("web_menu_blog"),
      "/precario": t("web_precario_titulo"),
      "/calculadora-de-rifa": t("web_calculadora"),
      "/calendario-de-atividades": t("web_calendario_titulo"),
      "/cartaz": t("web_cartaz_titulo"),
      "/comentarios": t("web_comentarios"),
      "/opiniao": t("web_op_titulo"),
      "/reportar-problema": t("web_bug_titulo"),
    };
    const pagina = traduzidas[caminho] ?? FIXED_TITLES_PT[caminho] ?? "";
    const conhecido = KNOWN_PATHS.includes(caminho) || !!GUIAS[caminho];
    document.title = pagina
      ? // a inicial, quando passa das 60 letras, fica sem o nome da app (como em `seo.py`)
        caminho === "/" && `${pagina} | ${nome}`.length > 60
        ? pagina
        : `${pagina.replace(/…$/, "")} | ${nome}`
      : conhecido
        ? nome
        : `${t("web_404_titulo")} | ${nome}`;
  }, [caminho, t, lingua]);

  // o tipo de ecra, para as estatisticas (uma vez por separador; o painel do dono nao conta)
  useEffect(() => {
    if (window.location.pathname === "/admin") return;
    void registarEcra();
    iniciarDesempenho();
  }, []);

  useEffect(() => {
    api
      .saude()
      .then((s) => {
        setVersao(s.versao);
        void registarServiceWorker(s.versao);
      })
      .catch(() => setVersao(""));
    api
      .publico()
      .then(setPublico)
      .catch(() => undefined); // sem isto o rodapé só não mostra o donativo e o contacto
  }, []);

  return (
    <>
      <Cabecalho
        tema={tema}
        mudarTema={mudarTema}
        visual={visual}
        mudarVisual={mudarVisual}
        donativoUrl={publico.donativo_url}
      />
      <main className="conteudo">
        <LimiteDeErro caminho={caminho}>
          <Suspense fallback={<p aria-busy="true">…</p>}>
            {caminho === "/tutorial" ? (
              <Tutorial />
            ) : caminho === "/video" ? (
              <Video />
            ) : caminho === "/sobre" ? (
              <About
                versao={versao}
                responsavel={publico.responsavel}
                contacto={publico.contacto}
                donativos={!!publico.donativo_url}
                publicidade={!!publico.anuncios_cliente}
              />
            ) : caminho === "/api-publica" ? (
              <Api />
            ) : caminho === "/sorteio" ? (
              <Sorteio qr={publico.qr} />
            ) : caminho === "/precario" ? (
              <Precario partilha={publico.partilha_editor} />
            ) : caminho === "/editor" ? (
              <Editor partilha={publico.partilha_editor} />
            ) : caminho === "/calculadora-de-rifa" ? (
              <Calculadora />
            ) : caminho === "/calendario-de-atividades" ? (
              <CalendarioAtividades />
            ) : caminho === "/cartaz" ? (
              <Cartaz />
            ) : caminho === "/como-fazer" ? (
              <IndiceGuias />
            ) : caminho === "/glossario-de-rifas" ? (
              <Glossario />
            ) : caminho === "/perguntas-frequentes" ? (
              <Faq />
            ) : caminho === "/blog" ? (
              <IndiceBlog />
            ) : caminho === "/blog-em-breve" ? (
              <Blog nome="em-breve" />
            ) : GUIAS[caminho] ? (
              <Guia nome={GUIAS[caminho]} responsavel={publico.responsavel} />
            ) : caminho === "/comentarios" ? (
              <Comentarios />
            ) : caminho === "/opiniao" ? (
              <DeixarComentario />
            ) : caminho === "/reportar-problema" ? (
              <ReportarProblema ativo={publico.problemas} />
            ) : caminho === "/changelog" ? (
              <Changelog />
            ) : caminho === "/termos" || caminho === "/privacidade" || caminho === "/contacto" ? (
              <PaginaTexto nome={caminho.slice(1)} />
            ) : caminho === "/admin" ? (
              <Admin />
            ) : caminho === "/criar" ? (
              <Gerador {...formulario} donativoUrl={publico.donativo_url} />
            ) : caminho === "/" ? (
              <Landing />
            ) : (
              <NaoEncontrada />
            )}
          </Suspense>
        </LimiteDeErro>
      </main>
      <Anuncio key={caminho} publico={publico} caminho={caminho} />
      <BotaoTopo />
      <AvisoCookies />
      <AvisoSessao />
      {versao && (
        <footer className="rodape">
          <span>v{versao}</span>
          <nav aria-label="Informação">
            <Ligacao para="/comentarios">{t("web_comentarios")}</Ligacao>
            <Ligacao para="/opiniao">{t("web_com_escrever")}</Ligacao>
            <Ligacao para="/reportar-problema">{t("web_reportar")}</Ligacao>
            <Ligacao para="/changelog">Changelog</Ligacao>
            <Ligacao para="/api-publica">API</Ligacao>
            <Ligacao para="/termos">{t("web_termos")}</Ligacao>
            <Ligacao para="/privacidade">{t("web_privacidade")}</Ligacao>
            {publico.contacto && <Ligacao para="/contacto">{t("web_contacto")}</Ligacao>}
            {publico.donativo_url && (
              <a href={publico.donativo_url} target="_blank" rel="noopener noreferrer" data-testid="donativo">
                {t("web_donativo")}
              </a>
            )}
          </nav>
        </footer>
      )}
    </>
  );
}

export function App() {
  return (
    <ProvedorDialogos>
      <ProvedorSessao>
        <Application />
      </ProvedorSessao>
    </ProvedorDialogos>
  );
}
