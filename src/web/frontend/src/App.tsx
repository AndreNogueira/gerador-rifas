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
import { BLOG, KNOWN_PATHS } from "./caminhos";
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
const Crachas = preguicoso(() => import("./Crachas").then((m) => ({ default: m.Crachas })));
const Bingo = preguicoso(() => import("./Bingo").then((m) => ({ default: m.Bingo })));
const FolhasOrganizacao = preguicoso(() =>
  import("./FolhasOrganizacao").then((m) => ({ default: m.FolhasOrganizacao })),
);
const Cartela = preguicoso(() => import("./Cartela").then((m) => ({ default: m.Cartela })));
const Quadro = preguicoso(() => import("./Quadro").then((m) => ({ default: m.Quadro })));
const Mesas = preguicoso(() => import("./Mesas").then((m) => ({ default: m.Mesas })));
const Modelos = preguicoso(() => import("./Modelos").then((m) => ({ default: m.Modelos })));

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
    max_numeros: 0,
  });
  const caminho = useLocalizacao().split("?")[0] ?? "/";
  const { sessao, falharEmFundo, sessaoRenovada, lista } = useSessao();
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
  const formulario = useFormulario(
    sessao,
    caminho === "/criar",
    falharEmFundo,
    sessaoRenovada,
    lista?.textos.length,
  );

  // o <title> de cada página vem do servidor (`/api/titulos`, o mesmo que ele já põe no HTML estático, com o pt-br próprio e o
  // editado no painel): uma só fonte (#318). Ao abrir, o título servido fica até a lista chegar; depois só muda ao navegar.
  const [titulos, setTitulos] = useState<{ lingua: string; mapa: Record<string, string> } | null>(null);
  useEffect(() => {
    let ativo = true;
    api
      .titulos()
      .then((r) => ativo && setTitulos({ lingua, mapa: r.titulos }))
      .catch(() => ativo && setTitulos({ lingua, mapa: {} })); // sem isto o separador fica só com o nome da app
    return () => {
      ativo = false;
    };
  }, [lingua]);

  useEffect(() => {
    const nome = t("app_nome");
    if (caminho === "/admin") document.title = `Painel | ${nome}`;
    else if (caminho !== "/" && !KNOWN_PATHS.includes(caminho) && !GUIAS[caminho])
      document.title = `${t("web_404_titulo")} | ${nome}`;
    else if (titulos?.lingua === lingua) document.title = titulos.mapa[caminho] ?? nome;
  }, [caminho, t, lingua, titulos]);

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
              <Calculadora maximo={publico.max_numeros} />
            ) : caminho === "/calendario-de-atividades" ? (
              <CalendarioAtividades />
            ) : caminho === "/cartaz" ? (
              <Cartaz />
            ) : caminho === "/crachas-e-certificados" ? (
              <Crachas />
            ) : caminho === "/cartoes-de-bingo" ? (
              <Bingo />
            ) : caminho === "/folhas-de-organizacao" ? (
              <FolhasOrganizacao />
            ) : caminho === "/cartela-de-rifa" ? (
              <Cartela />
            ) : caminho === "/quadro-de-numeros" ? (
              <Quadro />
            ) : caminho === "/mapa-de-mesas" ? (
              <Mesas />
            ) : caminho === "/modelos-de-rifa" ? (
              <Modelos />
            ) : caminho === "/como-fazer" ? (
              <IndiceGuias />
            ) : caminho === "/glossario-de-rifas" ? (
              <Glossario />
            ) : caminho === "/perguntas-frequentes" ? (
              <Faq />
            ) : caminho === "/blog" ? (
              <IndiceBlog />
            ) : BLOG[caminho] ? (
              <Blog key={caminho} nome={BLOG[caminho]} />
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
          <nav aria-label={t("web_rodape_info")}>
            <Ligacao para="/comentarios">{t("web_comentarios")}</Ligacao>
            <Ligacao para="/opiniao">{t("web_com_escrever")}</Ligacao>
            <Ligacao para="/reportar-problema">{t("web_reportar")}</Ligacao>
            <Ligacao para="/changelog">Changelog</Ligacao>
            <Ligacao para="/api-publica">API</Ligacao>
            <Ligacao para="/termos">{t("web_termos")}</Ligacao>
            <Ligacao para="/privacidade">{t("web_privacidade")}</Ligacao>
            {/* um ficheiro de texto, não uma página: os avisos de licença ficam na língua original (#576) */}
            <a href="/licencas.txt" data-testid="licencas">
              {t("web_licencas")}
            </a>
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
